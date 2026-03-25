<p align="center">
  <h1 align="center">🤖 12 Lessons from AI Agents</h1>
  <p align="center"><strong>Production-ready patterns for building multi-agent AI systems with LangGraph.</strong></p>
</p>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white" alt="Python"></a>
  <a href="https://langchain-ai.github.io/langgraph/"><img src="https://img.shields.io/badge/LangGraph-Orchestration-1C3C3C?logo=langchain&logoColor=white" alt="LangGraph"></a>
  <a href="https://python.langchain.com/"><img src="https://img.shields.io/badge/LangChain-Framework-1C3C3C?logo=langchain&logoColor=white" alt="LangChain"></a>
  <a href="https://deepmind.google/technologies/gemini/"><img src="https://img.shields.io/badge/Gemini_2.5_Flash-LLM-4285F4?logo=google&logoColor=white" alt="Gemini"></a>
  <a href="https://docs.pydantic.dev/"><img src="https://img.shields.io/badge/Pydantic-Structured_Output-E92063?logo=pydantic&logoColor=white" alt="Pydantic"></a>
</p>

---

## 📖 Overview

This repository contains **12 practical lessons** distilled from real-world experience building AI agents. Each lesson addresses a specific challenge in agent design — from managing token budgets and tool interfaces to system architecture and long-term evolution. The code examples are standalone Python scripts using the **Anthropic SDK**, **LangChain**, and **LangGraph**.

---

## 🗂️ Project Architecture

```
12 Lessons from AI Agents/
├── 📁 context-engineering/      # Lessons 1–4: Token budget & context management
│   ├── budget.py                #   Lesson 1: Token budget tracking & context gating
│   ├── filter.py                #   Lesson 2: Pre-filter tool outputs before agent sees them
│   ├── tools.py                 #   Lesson 3: Progressive disclosure — load only what's needed
│   └── filesystem.py            #   Lesson 4: Offload state to disk, keep context lean
│
├── 📁 tool-design/              # Lessons 5–7: Agent–tool interface design
│   ├── batch.py                 #   Lesson 5: Batch tool calls to eliminate round-trips
│   ├── sharper_tools.py         #   Lesson 6: Fewer, sharper tools beat many generic ones
│   └── redesign.py              #   Lesson 7: Iterative tool redesign (AskUserQuestion example)
│
├── 📁 architecture-patterns/    # Lessons 8–10: System-level design
│   ├── sub_agent.py             #   Lesson 8: Sub-agent isolation via LangGraph sub-graphs
│   ├── caching.py               #   Lesson 9: Prompt caching for 90% cost reduction
│   └── plain_file.py            #   Lesson 10: Glob + grep beats RAG for code search
│
└── 📁 verification-evolution/   # Lessons 11–12: Quality & lifecycle
    ├── verification.py          #   Lesson 11: Verification loops for self-checking agents
    └── task_tool.py             #   Lesson 12: Strip scaffolding as models improve
```

---

## 🧠 The 12 Lessons at a Glance

### 🪟 Context Engineering (Lessons 1–4)

| # | Lesson | File | Key Idea |
|---|--------|------|----------|
| 1 | **Context as budget** | `budget.py` | Track token usage; summarize old messages when budget runs low |
| 2 | **Filter before agent** | `filter.py` | Strip irrelevant fields at the tool level before the agent sees the output |
| 3 | **Progressive disclosure** | `tools.py` | Return top-N results by default; load more only on demand |
| 4 | **Filesystem offloading** | `filesystem.py` | Write intermediate state to `/tmp` files instead of keeping it in context |

### 🔧 Tool Design (Lessons 5–7)

| # | Lesson | File | Key Idea |
|---|--------|------|----------|
| 5 | **Batch tool calls** | `batch.py` | Check 20 employees in one call instead of 20 separate calls |
| 6 | **Fewer, sharper tools** | `sharper_tools.py` | Encapsulate workflows (lookup → availability → create) into one tool |
| 7 | **Iterative redesign** | `redesign.py` | Show failed vs. working tool designs; iterate toward clarity |

### 🏗️ Architecture Patterns (Lessons 8–10)

| # | Lesson | File | Key Idea |
|---|--------|------|----------|
| 8 | **Sub-agent isolation** | `sub_agent.py` | Supervisor routes tasks to specialized LangGraph sub-graphs |
| 9 | **Prompt caching** | `caching.py` | Reuse system prompts across calls for a 90% discount on cached tokens |
| 10 | **Simplicity first** | `plain_file.py` | `glob` + `grep` outperform RAG for structured code search |

### ✅ Verification & Evolution (Lessons 11–12)

| # | Lesson | File | Key Idea |
|---|--------|------|----------|
| 11 | **Verification loops** | `verification.py` | Self-checking with schema validation and test runners |
| 12 | **Strip scaffolding** | `task_tool.py` | Heavy scaffolding for weak models → trust the model as it improves |

---

## 🛠️ Tech Stack

| Library | Role |
|---------|------|
| `anthropic` | Claude API with native prompt caching support |
| `langchain-core` | Tool definitions, Pydantic schemas, BaseModel |
| `langgraph` | StateGraph orchestration, multi-agent supervision |
| `pydantic` | Structured output validation |

---

## 📊 Evaluation: Putting It All Together

Let's assess how these 12 lessons work as an integrated system. Here is a summary of what each lesson addresses and the measurable impact:

1. 🪙 **Context as budget**: Reduced tool definition overhead by 85% (from 72K+ tokens to under 10K)
2. 🔍 **Filter before agent**: 37% token reduction through pre-processing
3. 📂 **Progressive disclosure**: Maintained full tool access while loading only what is needed
4. 💾 **Filesystem offloading**: Kept agent context lean across multi-step workflows
5. ⚡ **Batch tool calls**: Eliminated 20+ inference round-trips per workflow
6. 🎯 **Fewer, sharper tools**: Claude Code runs with approximately 20 tools total
7. 🔄 **Iterative redesign**: 3 iterations on a single tool (AskUserQuestion) to get it right
8. 🧩 **Sub-agent isolation**: Clean context management through separate LangGraph sub-graphs
9. 💰 **Prompt caching**: 90% discount on cached input tokens (per Anthropic's pricing)
10. 🗂️ **Simplicity first**: Glob and grep outperformed RAG for code search
11. ✅ **Verification loops**: 2 to 3x quality improvement with self-checking
12. 🧹 **Strip scaffolding**: Lighter systems perform better as models improve

### 🔑 Key Patterns

1. **Lessons 1–4** all address the same root problem: context window scarcity. Each provides a different strategy for the same constraint.
2. **Lessons 5–7** focus on the interface between agent and tools. The tools themselves are straightforward, but the design of that interface determines agent effectiveness.
3. **Lessons 8–10** zoom out to system architecture. These patterns reduce cost, improve speed, and manage complexity.
4. **Lessons 11–12** address the lifecycle of an agent system. Verification ensures quality today, and evolution ensures quality tomorrow.

---

## 🚀 How to Improve It Further

1. 🔭 **Add observability**: Integrate LangSmith or Weights and Biases to trace agent trajectories, measure token consumption per step, and identify bottlenecks. LangGraph's checkpointing feature enables replaying and debugging individual agent decisions.
2. 🧠 **Implement memory systems**: Extend filesystem offloading with semantic memory using Mem0 or LangGraph's built-in persistence. This lets agents learn from past sessions and build cumulative knowledge across conversations.
3. 📏 **Build evaluation pipelines**: Create benchmark suites with realistic, multi-step tasks. Measure accuracy, token usage, latency, and error rates. Use these benchmarks to decide when to remove scaffolding and when to add new patterns.
4. 🕸️ **Explore multi-agent coordination**: Move beyond simple supervisor patterns to more sophisticated orchestration. LangGraph's conditional edges and parallel node execution enable complex coordination patterns without custom orchestration code.
5. ⚙️ **Adopt programmatic tool calling**: If you are using the Anthropic API, enable the code execution container to let agents batch and filter tool calls programmatically. This is the most direct path to implementing lessons 2 and 5 at the infrastructure level.
