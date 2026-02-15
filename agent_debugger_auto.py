"""
VMdebugger - Simple AI Agent Debugger
Supports both manual and automatic logging

Author: Vaibhav Marwaha <itsvm1102@gmail.com>
License: MIT
Repository: https://github.com/fabulousengineer0211/vmdebugger

Features:
- Manual logging: log_step() for full control
- Automatic logging: @trace_step decorator, with step() context manager
- Auto-trace LLM calls: auto_trace_llm_calls() wrapper
- Mix and match both approaches as needed
"""

import json
import time
import os
from datetime import datetime
import functools
from contextlib import contextmanager

# Global variable to store current trace
_current_trace = None

def start_trace(name):
    """Start a new trace"""
    global _current_trace
    _current_trace = {
        "name": name,
        "start_time": datetime.now().isoformat(),
        "steps": []
    }
    print(f"[DEBUG] Started trace: {name}")

def log_step(name, reasoning, status="success", error=None):
    """Log a single step (manual logging)"""
    if _current_trace is None:
        raise Exception("No trace started! Call start_trace() first")
    
    step = {
        "step_number": len(_current_trace["steps"]) + 1,
        "name": name,
        "reasoning": reasoning,
        "status": status,
        "error": error,
        "timestamp": datetime.now().isoformat()
    }
    _current_trace["steps"].append(step)
    
    status_icon = "[OK]" if status == "success" else "[FAIL]"
    print(f"{status_icon} Step {step['step_number']}: {name}")

def end_trace():
    """Save trace to file"""
    if _current_trace is None:
        raise Exception("No trace started! Call start_trace() first")
    
    _current_trace["end_time"] = datetime.now().isoformat()
    
    now = datetime.now()
    
    # Create traces directory with date subdirectory
    date_folder = now.strftime("%Y-%m-%d")
    traces_dir = os.path.join("traces", date_folder)
    
    try:
        if not os.path.exists(traces_dir):
            os.makedirs(traces_dir)
        use_traces_dir = True
    except (PermissionError, OSError) as e:
        print(f"[WARNING] Could not create date directory: {e}")
        traces_dir = "traces"
        try:
            if not os.path.exists(traces_dir):
                os.makedirs(traces_dir)
            use_traces_dir = True
        except (PermissionError, OSError) as e2:
            print(f"[WARNING] Could not create traces directory: {e2}")
            print("[WARNING] Saving trace in current directory instead")
            traces_dir = "."
            use_traces_dir = False
    
    # Save to JSON file with readable timestamp
    timestamp = now.strftime("%d_%m_%Y_%H_%M_%S")
    filename = f"trace_{timestamp}.json"
    
    if use_traces_dir:
        filepath = os.path.join(traces_dir, filename)
    else:
        filepath = filename
    
    try:
        with open(filepath, 'w') as f:
            json.dump(_current_trace, f, indent=2)
        
        print(f"\n[SUCCESS] Trace saved to {filepath}")
        print(f"[DEBUG] Open viewer.html and load this file to see details!")
        
        return filepath
    except (PermissionError, OSError) as e:
        import tempfile
        temp_dir = tempfile.gettempdir()
        filepath = os.path.join(temp_dir, filename)
        
        try:
            with open(filepath, 'w') as f:
                json.dump(_current_trace, f, indent=2)
            
            print(f"\n[WARNING] Could not save in working directory")
            print(f"[SUCCESS] Trace saved to temp directory: {filepath}")
            print(f"[DEBUG] Open viewer.html and load this file to see details!")
            
            return filepath
        except Exception as final_error:
            print(f"\n[ERROR] Could not save trace file: {final_error}")
            print("[ERROR] Please check write permissions")
            return None


# ==================== AUTOMATIC LOGGING FEATURES ====================

def trace_step(name=None, reasoning=None):
    """
    Decorator for automatic step tracing
    
    Usage:
        @trace_step(name="Generate queries", reasoning="Creating search queries")
        def generate_queries(topic):
            return call_llm(f"Generate queries about {topic}")
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            step_name = name or func.__name__
            step_reasoning = reasoning or f"Executing function: {func.__name__}"
            
            try:
                # Execute the function
                result = func(*args, **kwargs)
                
                # Log success
                log_step(
                    name=step_name,
                    reasoning=step_reasoning,
                    status="success"
                )
                
                return result
                
            except Exception as e:
                # Log failure
                log_step(
                    name=step_name,
                    reasoning=f"Error in {func.__name__}: {str(e)}",
                    status="failed",
                    error=str(e)
                )
                raise  # Re-raise the exception
        
        return wrapper
    return decorator


@contextmanager
def step(name, reasoning):
    """
    Context manager for automatic step tracing
    
    Usage:
        with step("Generate queries", "Creating search queries for topic"):
            result = call_llm("Generate queries")
    """
    try:
        # Start timing
        start_time = time.time()
        yield
        
        # If no exception, log success
        duration = time.time() - start_time
        log_step(
            name=name,
            reasoning=f"{reasoning} (completed in {duration:.2f}s)",
            status="success"
        )
        
    except Exception as e:
        # Log failure
        log_step(
            name=name,
            reasoning=f"{reasoning} - Failed: {str(e)}",
            status="failed",
            error=str(e)
        )
        raise  # Re-raise the exception


class AutoTracer:
    """
    Class-based auto-tracer with method tracking
    
    Usage:
        class MyAgent(AutoTracer):
            def step1(self):
                return "result"
    """
    def __init__(self, trace_name):
        start_trace(trace_name)
        self._trace_methods = True
    
    def __getattribute__(self, name):
        attr = object.__getattribute__(self, name)
        
        # Don't trace special methods or non-callables
        if name.startswith('_') or not callable(attr):
            return attr
        
        # Wrap methods with auto-logging
        @functools.wraps(attr)
        def traced_method(*args, **kwargs):
            try:
                result = attr(*args, **kwargs)
                log_step(
                    name=name,
                    reasoning=f"Executed method: {name}",
                    status="success"
                )
                return result
            except Exception as e:
                log_step(
                    name=name,
                    reasoning=f"Error in {name}: {str(e)}",
                    status="failed",
                    error=str(e)
                )
                raise
        
        return traced_method


def auto_trace_llm_calls(llm_function):
    """
    Automatically trace all calls to an LLM function
    
    Usage:
        call_ollama = auto_trace_llm_calls(call_ollama)
        # Now every call_ollama() is automatically traced!
    """
    @functools.wraps(llm_function)
    def wrapper(*args, **kwargs):
        # Extract prompt from args/kwargs
        prompt = args[0] if args else kwargs.get('prompt', 'Unknown prompt')
        
        # Truncate long prompts for readability
        prompt_preview = prompt[:100] + "..." if len(prompt) > 100 else prompt
        
        try:
            # Call the LLM
            result = llm_function(*args, **kwargs)
            
            # Auto-log the call
            log_step(
                name=f"LLM Call: {llm_function.__name__}",
                reasoning=f"Prompt: {prompt_preview}\n\nResponse: {result[:200]}..." if len(result) > 200 else result,
                status="success"
            )
            
            return result
            
        except Exception as e:
            # Auto-log the failure
            log_step(
                name=f"LLM Call: {llm_function.__name__}",
                reasoning=f"Prompt: {prompt_preview}\n\nError: {str(e)}",
                status="failed",
                error=str(e)
            )
            raise
    
    return wrapper
