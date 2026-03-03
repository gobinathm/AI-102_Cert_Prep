# Demo: Domain 3 — Implement an Agentic Solution

## What This Demo Covers

- Creating an agent with Foundry Agent Service tool definitions
- Agent reasoning: how an agent selects and sequences tool calls
- Multi-agent orchestration pattern (orchestrator + specialists)
- Human-in-the-Loop (HITL) checkpoint concept

## Running Without Azure (Simulation Mode)

The demo runs entirely offline in simulation mode, showing detailed step-by-step agent reasoning:

```bash
python demo_agents.py
```

**What you'll see:**
1. Agent receives a high-level goal
2. Agent decides which tool to call first
3. Agent processes tool results and decides next step
4. Agent completes all steps and generates final response

## Running With Azure (Real Mode)

```bash
pip install azure-ai-projects azure-identity

export PROJECT_CONNECTION_STRING="<your-foundry-project-connection-string>"
python demo_agents.py
```

## Key Exam Concepts

### Agent vs. Chatbot vs. Prompt Flow

| | Chatbot | Prompt Flow | Agent |
|--|---------|------------|-------|
| Input | User message | Trigger | Goal |
| Planning | None | Fixed steps | Dynamic |
| Tool use | None / limited | Defined nodes | Autonomous selection |
| Loops | No | No | Yes (re-plans) |

### Foundry Agent Service Built-in Tools

| Tool | Use Case |
|------|---------|
| `file_search` | RAG over uploaded files (vector store) |
| `code_interpreter` | Run Python, create charts, process Excel |
| `function` | Call custom REST APIs / Azure Functions |
| Azure AI Search | Query a connected search index |

### When to Use Which Framework

```
Simple, single agent, managed hosting → Foundry Agent Service
Complex, multi-agent, custom logic   → Semantic Kernel (Agent Framework)
```
