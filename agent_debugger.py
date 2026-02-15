import json
import time
import os
from datetime import datetime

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
    """Log a single step"""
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
    date_folder = now.strftime("%Y-%m-%d")  # Format: 2026-02-15
    traces_dir = os.path.join("traces", date_folder)
    
    try:
        if not os.path.exists(traces_dir):
            os.makedirs(traces_dir)
        use_traces_dir = True
    except (PermissionError, OSError) as e:
        # Fallback to flat traces/ directory
        print(f"[WARNING] Could not create date directory: {e}")
        traces_dir = "traces"
        try:
            if not os.path.exists(traces_dir):
                os.makedirs(traces_dir)
            use_traces_dir = True
        except (PermissionError, OSError) as e2:
            # Final fallback to current directory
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
        filepath = filename  # Save in current directory
    
    try:
        with open(filepath, 'w') as f:
            json.dump(_current_trace, f, indent=2)
        
        print(f"\n[SUCCESS] Trace saved to {filepath}")
        print(f"[DEBUG] Open viewer.html and load this file to see details!")
        
        return filepath
    except (PermissionError, OSError) as e:
        # Last resort: try to save in user's temp directory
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
