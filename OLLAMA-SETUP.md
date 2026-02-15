# Using Ollama - Free Local AI

Ollama lets you run AI models **on your computer** for free!

## Why Ollama?

✅ **Completely free** - No API keys, no costs  
✅ **Runs locally** - Your data stays private  
✅ **Easy to use** - Simple setup  
✅ **Fast** - No internet needed after download  
✅ **Multiple models** - Llama, Mistral, etc.

---

## Setup (10 minutes)

### Step 1: Install Ollama

**Download for Windows:**
Go to: https://ollama.com/download

Click **"Download for Windows"**

Run the installer and follow the prompts.

### Step 2: Install a Model

Open PowerShell and run:

```powershell
ollama pull llama3.2
```

This downloads the Llama 3.2 model (~2GB). 

**Wait for it to finish** (takes 2-5 minutes depending on your internet).

### Step 3: Test Ollama

```powershell
ollama run llama3.2
```

You should see a chat interface. Try asking it something:

```
>>> What is AI?
```

If it responds, **it works!** 

Type `/bye` to exit.

### Step 4: Install Python Requests Library

```bash
pip install requests
```

---

## Run the Agent

```bash
python real_agent_ollama.py
```

**Note:** First run takes 30-60 seconds per step (the model needs to "warm up").

---

## What You'll See

```
============================================================
Real Agent Example - Using Ollama (Free & Local)
============================================================

🔬 Researching: artificial intelligence

Using Ollama (local AI model)
This might take 30-60 seconds per step...

🔍 Started trace: Research: artificial intelligence
✅ Step 1: Generate search queries

🤔 Generating search queries...

📋 Search queries:
1. What is artificial intelligence?
2. History of AI development
3. AI applications in daily life

✅ Step 2: Create research outline

🤔 Creating research outline...

📝 Research outline:
I. Introduction to AI
II. Key Technologies
III. Real-world Applications
IV. Future of AI

✅ Step 3: Write summary

🤔 Writing summary...

📄 Summary:
Artificial intelligence (AI) refers to computer systems that can perform
tasks normally requiring human intelligence...
[full summary here]

✅ Step 4: Review and finalize
✅ Research complete!

✅ Trace saved to trace_1234567890.json
```

---

## Available Models

You can use different models:

**Small & Fast:**
```bash
ollama pull llama3.2        # 2GB, good balance
ollama pull phi3           # 2GB, Microsoft's model
```

**Larger & Better:**
```bash
ollama pull llama3.1:8b    # 4.7GB, very good
ollama pull mistral        # 4.1GB, fast & smart
```

**To use a different model**, edit line 16 in `real_agent_ollama.py`:

```python
def call_ollama(prompt, model="mistral"):  # Change this
```

---

## Troubleshooting

### "Cannot connect to Ollama"

**Solution 1:** Make sure Ollama is running
- Check your system tray (bottom-right)
- You should see the Ollama icon
- If not, search for "Ollama" in Start menu and run it

**Solution 2:** Start Ollama manually
```bash
ollama serve
```

Keep that terminal open and run the agent in a new terminal.

### "Model not found"

You need to download the model first:
```bash
ollama pull llama3.2
```

### Agent is slow

- First run is always slow (model loading)
- Subsequent runs are faster
- Try a smaller model if your computer is slow

### Computer requirements

**Minimum:**
- 8GB RAM
- 4GB free disk space

**Recommended:**
- 16GB RAM
- 10GB free disk space

---

## Comparison: OpenAI vs Ollama

| | **OpenAI** | **Ollama** |
|---|---|---|
| **Cost** | ~$0.01/run | Free |
| **Speed** | Fast (1-2s) | Slower (10-30s) |
| **Quality** | Better | Good |
| **Setup** | API key needed | Local install |
| **Privacy** | Sent to OpenAI | Stays on your PC |
| **Internet** | Required | Not required |

---

## Tips

### Make it faster:
- Use `llama3.2` (fastest)
- Close other programs
- Run on a computer with good CPU

### Make it better quality:
- Use `llama3.1:8b` or `mistral`
- Give clearer prompts
- Add examples in prompts

### Save money:
- Ollama is always free!
- Perfect for learning and experimentation
- Use OpenAI for production

---

## Next Steps

After you get it working:

1. **Try different topics** - Change line 104 in the code
2. **Try different models** - `ollama pull mistral` then change line 16
3. **Add more steps** - Make the agent do more research
4. **Compare results** - Run same topic with different models

---

## Key Takeaway

**You now have a completely free AI agent!**

- ✅ No API costs
- ✅ Runs on your computer
- ✅ Your debugger works with it
- ✅ Great for learning

**This is perfect for:**
- Learning agent development
- Experimenting with ideas
- Building prototypes
- Privacy-sensitive projects

---

Ready to try it? Follow the steps above!
