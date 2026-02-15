# VMdebugger - Automatic Tracing Guide

VMdebugger now supports **3 ways** to trace your agent: Manual, Semi-Automatic, and Fully Automatic!

---

## Option 1: Manual Logging (Original)

**Use when:** You want full control over what gets logged

```python
import agent_debugger as ad

ad.start_trace("My Agent")

# You manually log each step
ad.log_step(
    name="Step 1",
    reasoning="I'm doing this because...",
    status="success"
)

result = do_something()

ad.end_trace()
```

**Pros:** Full control, explicit  
**Cons:** Requires manual logging for each step

---

## Option 2: Decorator-Based Auto-Tracing ⭐

**Use when:** You want functions to automatically log themselves

```python
import agent_debugger_auto as ad

ad.start_trace("My Agent")

@ad.trace_step(name="Generate queries", reasoning="Creating search queries")
def generate_queries(topic):
    return call_llm(f"Generate queries about {topic}")
    # ✅ Automatically logs success/failure!

# Just call the function - it auto-logs!
queries = generate_queries("AI")

ad.end_trace()
```

**Pros:** Clean, reusable, catches errors automatically  
**Cons:** Need to decorate each function

---

## Option 3: Context Manager Auto-Tracing ⭐⭐

**Use when:** You want to trace code blocks

```python
import agent_debugger_auto as ad

ad.start_trace("My Agent")

# Automatically traces this entire block
with ad.step("Generate queries", "Creating search queries"):
    queries = call_llm("Generate queries about AI")
    # ✅ Automatically logs success when block exits
    # ✅ Automatically logs failure if exception occurs

with ad.step("Create outline", "Building structure"):
    outline = call_llm("Create outline")

ad.end_trace()
```

**Pros:** Most flexible, wrap any code block  
**Cons:** Indentation required

---

## Option 4: Auto-Trace ALL LLM Calls ⭐⭐⭐ (BEST!)

**Use when:** You want EVERY LLM call automatically traced

```python
import agent_debugger_auto as ad

# Wrap your LLM function ONCE
call_ollama = ad.auto_trace_llm_calls(call_ollama)

ad.start_trace("My Agent")

# Now EVERY call is automatically traced!
queries = call_ollama("Generate queries")    # ✅ Auto-logged
outline = call_ollama("Create outline")      # ✅ Auto-logged
summary = call_ollama("Write summary")       # ✅ Auto-logged

ad.end_trace()
```

**Pros:** Zero manual logging, catches everything automatically  
**Cons:** Less control over step names/reasoning

---

## Comparison Table

| Feature | Manual | Decorator | Context Manager | Auto-LLM |
|---------|--------|-----------|-----------------|----------|
| Setup effort | Medium | Medium | Low | Very Low |
| Code changes | High | Medium | Low | Minimal |
| Auto error handling | ❌ | ✅ | ✅ | ✅ |
| Custom reasoning | ✅ | ✅ | ✅ | ⚠️ Limited |
| Flexibility | High | Medium | High | Low |
| Best for | Complex logic | Reusable functions | Quick prototyping | Simple agents |

---

## Real-World Example: Compare All Approaches

### Manual (Old Way):
```python
ad.start_trace("Research Agent")

try:
    result = call_llm("Generate queries")
    ad.log_step("Generate queries", "Creating queries", "success")
except Exception as e:
    ad.log_step("Generate queries", "Failed", "failed", str(e))

try:
    result = call_llm("Create outline")
    ad.log_step("Create outline", "Building outline", "success")
except Exception as e:
    ad.log_step("Create outline", "Failed", "failed", str(e))

ad.end_trace()
```
Lines of code: **12 lines**

### With Context Managers (New Way):
```python
ad.start_trace("Research Agent")

with ad.step("Generate queries", "Creating search queries"):
    result = call_llm("Generate queries")

with ad.step("Create outline", "Building outline"):
    result = call_llm("Create outline")

ad.end_trace()
```
Lines of code: **8 lines** (33% less code!)

### With Auto-LLM (Easiest Way):
```python
call_llm = ad.auto_trace_llm_calls(call_llm)  # Wrap once

ad.start_trace("Research Agent")
result = call_llm("Generate queries")
result = call_llm("Create outline")
ad.end_trace()
```
Lines of code: **5 lines** (58% less code!)

---

## Recommendation

**For beginners:** Use Context Managers (`with ad.step(...)`)  
**For production:** Use Auto-LLM tracing  
**For complex agents:** Use Decorators  
**For full control:** Use Manual logging

---

## Error Handling

All automatic approaches catch errors automatically:

```python
with ad.step("Risky operation", "This might fail"):
    result = might_fail()  # If this throws, it's auto-logged as failed!
    # No try-catch needed!
```

The trace will show:
- ✅ Success if no exception
- ❌ Failed with error message if exception occurs

---

## Migration Guide

**From manual logging:**
```python
# Before:
try:
    result = call_llm("query")
    ad.log_step("Step 1", "...", "success")
except Exception as e:
    ad.log_step("Step 1", "...", "failed", str(e))

# After:
with ad.step("Step 1", "..."):
    result = call_llm("query")
```

**From no logging:**
```python
# Before:
call_llm = original_call_llm

# After:
call_llm = ad.auto_trace_llm_calls(original_call_llm)
# Done! Now everything is traced automatically
```
