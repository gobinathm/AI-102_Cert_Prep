# Domain 3: Implement an Agentic Solution
## Weight: 5–10%

---

## Overview

The smallest domain by weight but newly important since December 2025. Agents are AI systems that autonomously plan and execute multi-step tasks. Know the architecture and the two frameworks: **Foundry Agent Service** (managed, low-code) and **Microsoft Agent Framework / Semantic Kernel** (code-first).

---

## 3.1 What Is an AI Agent?

An **AI agent** is an AI system that:
1. Receives a **goal** (not step-by-step instructions)
2. **Plans** how to achieve it autonomously
3. **Executes** using tools (APIs, functions, searches)
4. **Evaluates** results and adjusts its approach
5. **Completes** the goal or escalates to a human

### Agent vs. Chatbot vs. Workflow

| Aspect | Chatbot | Workflow | Agent |
|--------|---------|----------|-------|
| Input | User message | Trigger event | Goal/task |
| Autonomy | Low (reactive) | Low (scripted) | High (self-directed) |
| Planning | None | Predefined | Dynamic |
| Tool use | Limited | Fixed sequence | Dynamic selection |
| Error handling | None | Retry logic | Self-correction |

### Agent Components

```
Agent
├── Model          (LLM: GPT-4o for reasoning)
├── Instructions   (system prompt defining agent role)
├── Tools          (functions, APIs the agent can call)
│   ├── Code interpreter (run Python code)
│   ├── File search (search uploaded files — RAG)
│   ├── Function calling (custom REST/SDK calls)
│   └── Azure AI Search (search an index)
└── Memory
    ├── Thread      (conversation history)
    └── Vector store (long-term document memory)
```

---

## 3.2 Microsoft Foundry Agent Service

The **managed, hosted** option for agents. No infrastructure to manage.

### Key Concepts

| Concept | Description |
|---------|-------------|
| Agent | The AI entity with model + instructions + tools |
| Thread | A conversation session with stored message history |
| Message | A single input or output within a thread |
| Run | An invocation of the agent on a thread |
| Tool | Capability the agent can invoke (code interpreter, file search, function) |
| Vector Store | File-based RAG storage for the agent's knowledge |

### Creating an Agent (Python SDK)

```python
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

client = AIProjectClient.from_connection_string(
    conn_str=os.environ["PROJECT_CONNECTION_STRING"],
    credential=DefaultAzureCredential()
)

# Create an agent
agent = client.agents.create_agent(
    model="gpt-4o",
    name="policy-assistant",
    instructions="You are a helpful assistant that answers questions about company policy. "
                 "Use the file search tool to find relevant policy documents.",
    tools=[{"type": "file_search"}]
)

# Create a thread (conversation session)
thread = client.agents.create_thread()

# Add a user message
client.agents.create_message(
    thread_id=thread.id,
    role="user",
    content="What is the PTO policy for new employees?"
)

# Run the agent
run = client.agents.create_and_process_run(
    thread_id=thread.id,
    assistant_id=agent.id
)

# Retrieve the response
messages = client.agents.list_messages(thread_id=thread.id)
print(messages.data[0].content[0].text.value)
```

### Built-in Tools

| Tool | What It Does | Cost |
|------|-------------|------|
| Code interpreter | Runs Python code, creates charts | Per session |
| File search | RAG over uploaded files (vector store) | Per GB stored |
| Function calling | Calls custom functions you define | Free (your compute) |
| Azure AI Search | Searches a connected index | Per query |

---

## 3.3 Microsoft Agent Framework (Semantic Kernel)

**Code-first** multi-agent framework for complex orchestration. Built on the open-source Semantic Kernel library.

### When to Use Semantic Kernel vs. Foundry Agent Service

| Factor | Foundry Agent Service | Semantic Kernel |
|--------|----------------------|-----------------|
| Setup complexity | Low (managed) | High (code-first) |
| Multi-agent support | Basic | Advanced |
| Custom orchestration | Limited | Fully flexible |
| Language | Python, C# | Python, C#, Java |
| Best for | Single-agent, managed | Complex multi-agent pipelines |

### Multi-Agent Patterns

**Orchestrator + Specialist pattern** (most common on exam):

```
User Request
     ↓
Orchestrator Agent (plans and delegates)
     ├── Research Agent (searches documents/web)
     ├── Analysis Agent (analyzes findings)
     └── Writer Agent (drafts response)
     ↓
Final Response
```

**Key orchestration concepts**:
- **Orchestrator** — Receives the goal, breaks it into sub-tasks, delegates
- **Specialist agent** — Handles a specific domain or capability
- **Handoff** — Transfer of context between agents
- **Human-in-the-loop (HITL)** — Pause execution for human approval at defined checkpoints

### Autonomous Workflow Design

```python
# Semantic Kernel agent with automatic function calling
import semantic_kernel as sk
from semantic_kernel.agents import ChatCompletionAgent

kernel = sk.Kernel()
# Add plugins (tools)
kernel.add_plugin(plugin=SearchPlugin(), plugin_name="search")
kernel.add_plugin(plugin=EmailPlugin(), plugin_name="email")

agent = ChatCompletionAgent(
    kernel=kernel,
    name="TaskAgent",
    instructions="Complete the user's task using available tools."
)
```

---

## 3.4 Testing, Optimizing, and Deploying Agents

### Testing Checklist

| Test Type | What to Verify |
|-----------|---------------|
| Unit test tools | Each tool function returns correct output |
| Integration test | Agent selects correct tools for given inputs |
| Adversarial test | Agent handles ambiguous or harmful inputs safely |
| Multi-turn test | Agent maintains context across conversation turns |
| Termination test | Agent stops when goal is complete (not infinite loop) |

### Optimization Techniques

- **Refine system prompt** — More specific instructions = better tool selection
- **Reduce tool set** — Fewer tools = less confusion about which to use
- **Add examples** — Few-shot examples in system prompt for edge cases
- **Implement reflection** — Agent critiques its own output before returning
- **Set max iterations** — Prevent infinite loops with step limits

### Deployment Options

| Option | Use Case |
|--------|---------|
| Foundry Agent Service endpoint | Managed, scalable REST API |
| Azure Container Apps | Custom container deployment |
| Azure Functions | Event-driven agent execution |

---

## Practice Questions — Domain 3

**Q1**: Your company needs to build an AI system that monitors order processing, detects anomalies, gathers context from multiple databases, drafts alerts, and sends them to the appropriate team — all without human intervention. Which type of solution should you implement?

A) A chatbot with intent recognition using CLU
B) A custom Question Answering knowledge base
C) An autonomous AI agent using Microsoft Foundry Agent Service
D) A Prompt Flow with multiple LLM nodes

**Answer: C** — An autonomous multi-step, tool-using workflow without human intervention is the definition of an agentic solution. Chatbots (A) are reactive, not autonomous. Custom QA (B) is for knowledge retrieval only. Prompt Flow (D) is for orchestrated pipelines but isn't autonomous.

---

**Q2**: You are building a multi-agent system where one agent coordinates four specialist agents (researcher, analyst, writer, reviewer). The orchestrator must route tasks, collect outputs, and synthesize the final result. Which framework best supports this?

A) Microsoft Foundry Agent Service (built-in tools only)
B) Microsoft Agent Framework (Semantic Kernel) with orchestrator pattern
C) Azure Logic Apps with AI connector
D) Azure Functions with durable workflows

**Answer: B** — Semantic Kernel is designed for complex multi-agent orchestration with custom routing logic. Foundry Agent Service (A) is better for simpler single-agent scenarios. Logic Apps (C) and Functions (D) are general workflow tools, not AI agent frameworks.

---

## Related Documentation

- [Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/ai-studio/how-to/agents)
- [Semantic Kernel documentation](https://learn.microsoft.com/en-us/semantic-kernel/overview/)
- [AI agent patterns](https://learn.microsoft.com/en-us/azure/ai-studio/concepts/agents)
