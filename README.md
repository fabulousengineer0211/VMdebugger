# VMdebugger

<div align="center">

**The simplest AI agent debugger that actually shows you what your agent is thinking**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![GitHub stars](https://img.shields.io/github/stars/fabulousengineer0211/vmdebugger.svg?style=social&label=Star)](https://github.com/fabulousengineer0211/vmdebugger)

[Quick Start](#quick-start) • [Features](#features) • [Demo](#demo) • [Docs](#documentation) • [Examples](#examples)

</div>

---

## 🎯 What is VMdebugger?

A lightweight, privacy-first debugging tool for AI agents that solves 2 critical problems:

1. **WHERE** - See exactly which step failed in multi-step agent tasks
2. **WHY** - Understand your agent's actual reasoning at each decision point

No cloud accounts. No API keys. No complex setup. **Just 3 files and you're debugging.**

---

## 🚀 Quick Start

```bash
# 1. Clone the repo
git clone https://github.com/fabulousengineer0211/vmdebugger.git
cd vmdebugger

# 2. Add 4 lines to your agent
python your_agent.py  # See example below

# 3. View the traces
python viewer_server.py
# Open http://localhost:8000
```

### Add to Your Agent (4 lines!)

```python
import agent_debugger_auto as ad

def my_agent():
    ad.start_trace("My Agent")  # 1. Start
    
    with ad.step("Generate", "Creating response"):  # 2. Wrap your code
        result = call_llm("prompt")
    
    ad.end_trace()  # 3. Done!
```

**That's it!** Open the viewer and see your agent's thought process.

---

## ✨ Features

### Core Features
- ✅ **Automatic error catching** - No try-catch needed
- ✅ **Timing per step** - See performance bottlenecks
- ✅ **Agent's actual reasoning** - Not just developer logs
- ✅ **Date-based organization** - Clean trace management
- ✅ **Professional UI** - VS Code-inspired design
- ✅ **Delete old traces** - One-click cleanup

### Why VMdebugger?
- 🔒 **100% Private** - Everything runs locally
- 🆓 **Completely Free** - No usage limits
- 🚫 **Zero Dependencies** - Just Python stdlib
- 📦 **Tiny** - ~50KB total package
- 🎨 **Framework Agnostic** - Works with any LLM
- ⚡ **5-Minute Setup** - No learning curve

---

## 🎬 Demo

### Problem: Agent fails but you don't know where or why

**Before VMdebugger:**
```
Error: Something went wrong
(No idea which step or why)
```

**After VMdebugger:**
```
✓ Step 1: Generate queries (5.2s) - Success
✓ Step 2: Create outline (10.3s) - Success  
✓ Step 3: Write introduction (4.1s) - Success
✗ Step 4: Validate content (0.0s) - FAILED
  Error: Content too short (got 436 chars, need 500)
  
  Agent's reasoning: "Checking content quality..."
```

**Now you know:**
- WHERE: Step 4 validation
- WHY: Content didn't meet length requirement
- WHAT: Agent's reasoning at each step

### Real Agent Output in Viewer

The viewer shows:
- Timeline of all steps
- Success/failure status
- Execution time per step
- **Agent's actual thoughts** (not developer logs!)
- Full error messages with context

---

## 📊 Comparison

| Feature | VMdebugger | LangSmith | LangFuse | Print/Log Statements |
|---------|------------|-----------|----------|----------------------|
| **Setup Time** | 2 minutes | 30+ minutes | 30+ minutes | Immediate |
| **Cost** | Free | $$ after free tier | Free tier | Free |
| **Privacy** | 100% local | Cloud | Cloud | Local |
| **Dependencies** | 0 | Many | Many | 0 |
| **Framework** | Any | LangChain | Any | Any |
| **Agent Reasoning** | ✅ Shows AI's thoughts | ✅ | ✅ | ❌ Just output |
| **Auto Error Handling** | ✅ | ✅ | ✅ | ❌ Manual |
| **Timeline View** | ✅ | ✅ | ✅ | ❌ Text only |
| **Offline** | ✅ | ❌ | ❌ | ✅ |

**Use VMdebugger when:** You want simple, local debugging without cloud accounts

**Use LangSmith when:** You need production monitoring with team features

**Use print() when:** Debugging trivial scripts

---

## 📖 Documentation

- [Quick Start Guide](QUICKSTART.md) - Get started in 5 minutes
- [Auto-Tracing Guide](AUTO_TRACING_GUIDE.md) - Advanced features
- [Contributing](CONTRIBUTING.md) - How to contribute

---

## 🎓 Examples

### Example 1: Simple Agent
```python
import agent_debugger_auto as ad

ad.start_trace("Research Agent")

with ad.step("Generate queries", "Creating search queries"):
    queries = call_llm("Generate 3 queries about AI")

with ad.step("Summarize", "Writing summary"):
    summary = call_llm("Summarize the research")

ad.end_trace()
```

### Example 2: Capture Agent's Reasoning
```python
# Ask the agent to explain its thinking
prompt = "Generate a title and explain WHY you chose it"
response = call_llm(prompt)

# Log the agent's actual reasoning
ad.log_step("Generate title", response, "success")
```

See [`math_solver_agent.py`](math_solver_agent.py) for a complete working example.

---

## 🏗️ Architecture

```
VMdebugger/
├── agent_debugger_auto.py    # Main SDK (import this)
├── viewer.html                # Web UI
├── viewer_server.py           # Local server
├── view_traces.bat/.sh        # Quick launchers
└── traces/                    # Your debugging data
    └── 2026-02-15/
        └── trace_*.json
```

**Total size:** ~50KB  
**Runtime dependencies:** None (requests only for LLM calls)

---

## 🤝 Contributing

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Ways to Contribute
- 🐛 Report bugs
- 💡 Suggest features  
- 📝 Improve documentation
- 🔧 Submit pull requests
- ⭐ Star the repo!

---

## 📜 License

MIT License - see [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

VMdebugger was inspired by existing agent observability tools like [LangSmith](https://github.com/langchain-ai/langsmith-sdk), [LangFuse](https://github.com/langfuse/langfuse), and [Phoenix](https://github.com/Arize-ai/phoenix) by Arize AI. These projects demonstrated the critical need for debugging AI agents in production.

VMdebugger takes a different approach:
- **Simplicity over features** - Just what you need, nothing more
- **Privacy-first** - 100% local, no cloud required
- **Zero setup** - No accounts, no API keys, no configuration
- **Framework agnostic** - Works with any LLM or framework
- **Completely independent implementation** - Written from scratch

Special thanks to the open source AI community for making agent development accessible to everyone.

---

<div align="center">

## ⭐ Star History

If VMdebugger helps you debug your agents, please star the repo!

---

**Made with ❤️ by [Vaibhav Marwaha](mailto:itsvm1102@gmail.com)**  
*Simple debugging for complex agents*

[Report Bug](https://github.com/fabulousengineer0211/vmdebugger/issues) • [Request Feature](https://github.com/fabulousengineer0211/vmdebugger/issues) • [Discussions](https://github.com/fabulousengineer0211/vmdebugger/discussions)

</div>
