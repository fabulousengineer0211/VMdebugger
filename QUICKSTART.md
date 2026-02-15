# VMdebugger Quick Start

Get started in 5 minutes!

## Installation

```bash
# Clone the repository
git clone https://github.com/fabulousengineer0211/vmdebugger.git
cd vmdebugger
```

That's it! No dependencies to install (except `requests` if you're using LLMs).

## Basic Usage

### 1. Add to Your Agent

```python
import agent_debugger_auto as ad

def my_agent(topic):
    # Start trace
    ad.start_trace(f"Research: {topic}")
    
    # Wrap your code with automatic logging
    with ad.step("Generate queries", "Creating search queries"):
        queries = call_llm(f"Generate queries about {topic}")
    
    with ad.step("Create summary", "Writing summary"):
        summary = call_llm(f"Summarize {topic}")
    
    # End trace
    ad.end_trace()
    
    return summary
```

### 2. View Results

```bash
# Start the viewer
python viewer_server.py

# Open browser to http://localhost:8000
# Click on your trace to see the agent's reasoning!
```

## Example

See `math_solver_agent.py` for a complete working example.

## Next Steps

- Read `AUTO_TRACING_GUIDE.md` for advanced features
- Check out different logging approaches
- Try with your own agents!
