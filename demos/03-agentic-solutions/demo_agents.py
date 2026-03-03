"""
AI-102 Domain 3 Demo: Implement an Agentic Solution
-----------------------------------------------------
Demonstrates:
- Creating an agent with Microsoft Foundry Agent Service
- Defining tools (function calling)
- Creating threads and running agents
- Multi-agent orchestration pattern (conceptual)

Runs in SIMULATION MODE if environment variables are not set.
No Azure account required to learn from this demo.

Prerequisites (real mode):
    pip install azure-ai-projects azure-identity

Environment variables:
    PROJECT_CONNECTION_STRING=<your-foundry-project-connection-string>
"""

import os
import json

SIMULATION_MODE = not os.environ.get("PROJECT_CONNECTION_STRING")


# ──────────────────────────────────────────────────────────────
# Tool Definitions — Functions the agent can call
# ──────────────────────────────────────────────────────────────
# In real Foundry Agent Service, you define tools as function schemas
# The agent decides WHICH tool to call based on the user's goal

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_inventory_level",
            "description": "Returns current inventory level for a product",
            "parameters": {
                "type": "object",
                "properties": {
                    "product_id": {
                        "type": "string",
                        "description": "The product SKU identifier"
                    }
                },
                "required": ["product_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_purchase_order",
            "description": "Creates a purchase order to restock a product",
            "parameters": {
                "type": "object",
                "properties": {
                    "product_id": {"type": "string"},
                    "quantity": {"type": "integer", "description": "Units to order"},
                    "supplier_id": {"type": "string"}
                },
                "required": ["product_id", "quantity", "supplier_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "notify_warehouse_manager",
            "description": "Sends notification to warehouse manager",
            "parameters": {
                "type": "object",
                "properties": {
                    "message": {"type": "string"},
                    "priority": {"type": "string", "enum": ["low", "medium", "high"]}
                },
                "required": ["message", "priority"]
            }
        }
    }
]


def simulate_tool_call(tool_name: str, args: dict) -> str:
    """Simulate tool responses for demo purposes."""
    if tool_name == "get_inventory_level":
        return json.dumps({
            "product_id": args["product_id"],
            "current_stock": 12,
            "minimum_threshold": 50,
            "reorder_point": 30,
            "status": "BELOW_THRESHOLD"
        })
    elif tool_name == "create_purchase_order":
        return json.dumps({
            "order_id": "PO-20240315-001",
            "status": "CREATED",
            "product_id": args["product_id"],
            "quantity": args["quantity"],
            "estimated_delivery": "2024-03-22"
        })
    elif tool_name == "notify_warehouse_manager":
        return json.dumps({
            "notification_id": "NOTIF-12345",
            "status": "SENT",
            "recipient": "warehouse.manager@company.com"
        })
    return json.dumps({"error": "Unknown tool"})


# ──────────────────────────────────────────────────────────────
# Simulation: Show agent reasoning and tool calls
# ──────────────────────────────────────────────────────────────
def simulate_agent_run():
    """
    Simulate what an agent does when given a goal.

    AI-102 Key Concept:
    An agent:
    1. Receives a HIGH-LEVEL GOAL (not step-by-step instructions)
    2. Plans which tools to call and in what order
    3. Executes tools autonomously
    4. Synthesizes results into a final response
    """
    print("\n" + "="*60)
    print("SIMULATION MODE — Agent: Inventory Replenishment Agent")
    print("="*60)

    agent_config = {
        "model": "gpt-4o",
        "name": "inventory-replenishment-agent",
        "instructions": (
            "You are an autonomous inventory management agent. "
            "Your goal is to ensure product stock levels stay above minimum thresholds. "
            "When stock is below the reorder point, check the supplier and create a "
            "purchase order. Always notify the warehouse manager when orders are placed. "
            "Complete all tasks without requiring human input."
        ),
        "tools": [t["function"]["name"] for t in TOOLS]
    }

    print(f"\n[AGENT CONFIG]")
    print(f"  Model: {agent_config['model']}")
    print(f"  Name: {agent_config['name']}")
    print(f"  Available tools: {agent_config['tools']}")

    # Simulate the thread and user message
    print("\n[THREAD CREATED] thread_id=thread_abc123")
    print("\n[USER MESSAGE] 'Check inventory for product SKU-7890 and handle any issues.'")

    # Simulate agent reasoning and tool calls
    print("\n[AGENT REASONING]")
    print("  → Goal: Check inventory and handle issues for SKU-7890")
    print("  → Step 1: Call get_inventory_level to check current stock")

    # Tool call 1
    result1 = simulate_tool_call("get_inventory_level", {"product_id": "SKU-7890"})
    result1_data = json.loads(result1)
    print(f"\n[TOOL CALL] get_inventory_level(product_id='SKU-7890')")
    print(f"[TOOL RESULT] {json.dumps(result1_data, indent=2)}")

    print("\n[AGENT REASONING]")
    print(f"  → Current stock: {result1_data['current_stock']} units")
    print(f"  → Minimum threshold: {result1_data['minimum_threshold']} units")
    print(f"  → Status: {result1_data['status']}")
    print(f"  → Decision: Stock is BELOW threshold. Creating purchase order.")
    print(f"  → Step 2: Call create_purchase_order")

    # Tool call 2
    result2 = simulate_tool_call("create_purchase_order", {
        "product_id": "SKU-7890",
        "quantity": 100,
        "supplier_id": "SUPPLIER-001"
    })
    result2_data = json.loads(result2)
    print(f"\n[TOOL CALL] create_purchase_order(product_id='SKU-7890', quantity=100, supplier_id='SUPPLIER-001')")
    print(f"[TOOL RESULT] {json.dumps(result2_data, indent=2)}")

    print("\n[AGENT REASONING]")
    print(f"  → Purchase order created: {result2_data['order_id']}")
    print(f"  → Step 3: Notify warehouse manager")

    # Tool call 3
    result3 = simulate_tool_call("notify_warehouse_manager", {
        "message": f"Purchase order {result2_data['order_id']} created for SKU-7890. "
                   f"100 units expected {result2_data['estimated_delivery']}.",
        "priority": "medium"
    })
    result3_data = json.loads(result3)
    print(f"\n[TOOL CALL] notify_warehouse_manager(...)")
    print(f"[TOOL RESULT] {json.dumps(result3_data, indent=2)}")

    print("\n[AGENT FINAL RESPONSE]")
    print("  Inventory check for SKU-7890 complete:")
    print(f"  - Current stock: {result1_data['current_stock']} units (below threshold of {result1_data['minimum_threshold']})")
    print(f"  - Purchase order {result2_data['order_id']} placed for 100 units")
    print(f"  - Estimated delivery: {result2_data['estimated_delivery']}")
    print(f"  - Warehouse manager notified (notification {result3_data['notification_id']})")
    print("\n[RUN STATUS] completed")


# ──────────────────────────────────────────────────────────────
# Multi-Agent Orchestration Pattern (Conceptual)
# ──────────────────────────────────────────────────────────────
def explain_multi_agent_pattern():
    """
    Explain the multi-agent orchestration pattern.

    AI-102 Exam: Know the difference between:
    - Foundry Agent Service (managed, simpler)
    - Semantic Kernel (code-first, complex multi-agent)
    """
    print("\n" + "="*60)
    print("MULTI-AGENT ORCHESTRATION PATTERN")
    print("="*60)

    pattern = {
        "orchestrator": {
            "role": "Coordinator",
            "model": "gpt-4o",
            "instructions": "Break down complex tasks and delegate to specialists.",
            "tools": ["delegate_to_researcher", "delegate_to_analyst", "delegate_to_writer"]
        },
        "specialists": [
            {
                "name": "researcher",
                "role": "Find relevant information",
                "tools": ["web_search", "document_search"]
            },
            {
                "name": "analyst",
                "role": "Analyze and synthesize information",
                "tools": ["data_analysis", "comparison"]
            },
            {
                "name": "writer",
                "role": "Draft final output",
                "tools": ["format_document", "spell_check"]
            }
        ]
    }

    print("\nOrchestrator receives goal:")
    print("  'Research competitors, analyze their pricing, and draft a report'")
    print("\nOrchestrator delegates:")
    print("  → researcher: 'Find competitor pricing data'")
    print("     [researcher uses web_search, document_search]")
    print("  → analyst: 'Analyze pricing data: {researcher_output}'")
    print("     [analyst uses data_analysis, comparison]")
    print("  → writer: 'Draft report from analysis: {analyst_output}'")
    print("     [writer uses format_document, spell_check]")
    print("  → Final: Return formatted report to user")

    print("\n[KEY EXAM DISTINCTIONS]")
    print("  Foundry Agent Service: managed hosting, single-agent focus, built-in tools")
    print("  Semantic Kernel: code-first, complex multi-agent, custom orchestration")
    print("  Use Semantic Kernel when: you need custom routing, retries, complex orchestration")


# ──────────────────────────────────────────────────────────────
# Real Azure Mode
# ──────────────────────────────────────────────────────────────
def run_real_agent():
    """Run with real Azure Foundry Agent Service."""
    from azure.ai.projects import AIProjectClient
    from azure.identity import DefaultAzureCredential

    client = AIProjectClient.from_connection_string(
        conn_str=os.environ["PROJECT_CONNECTION_STRING"],
        credential=DefaultAzureCredential()
    )

    # Create agent with function calling tools
    agent = client.agents.create_agent(
        model="gpt-4o",
        name="inventory-agent",
        instructions=(
            "You are an autonomous inventory management agent. "
            "Check stock levels and create purchase orders when needed."
        ),
        tools=TOOLS
    )
    print(f"Created agent: {agent.id}")

    # Create thread and run
    thread = client.agents.create_thread()
    client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Check inventory for SKU-7890 and handle any issues."
    )

    run = client.agents.create_and_process_run(
        thread_id=thread.id,
        assistant_id=agent.id
    )
    print(f"Run status: {run.status}")

    messages = client.agents.list_messages(thread_id=thread.id)
    print(f"Agent response: {messages.data[0].content[0].text.value}")

    # Clean up
    client.agents.delete_agent(agent.id)


# ──────────────────────────────────────────────────────────────
# Main
# ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=== AI-102 Domain 3: Agentic Solutions Demo ===")

    if SIMULATION_MODE:
        print("\n[INFO] Running in SIMULATION MODE (no Azure credentials found)")
        print("[INFO] Set PROJECT_CONNECTION_STRING to run with real Azure resources\n")
        simulate_agent_run()
        explain_multi_agent_pattern()
    else:
        print("\n[INFO] Running with real Azure Foundry Agent Service")
        run_real_agent()

    print("\n✅ Domain 3 demo complete!")
    print("\nKey AI-102 exam reminders:")
    print("  - Agents receive GOALS, not step-by-step instructions")
    print("  - Agents autonomously select which tools to call")
    print("  - Thread = conversation session; Run = one agent execution")
    print("  - Use Foundry Agent Service for managed, simple agents")
    print("  - Use Semantic Kernel for complex multi-agent orchestration")
    print("  - Human-in-the-Loop (HITL) = checkpoint before critical actions")
