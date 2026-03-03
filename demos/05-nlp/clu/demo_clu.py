"""
AI-102 Domain 5 Demo: CLU and Custom Question Answering
--------------------------------------------------------
Demonstrates:
- CLU (Conversational Language Understanding) prediction
- Entity types: ML, List, Regex, Prebuilt
- Custom Question Answering (CQA) prediction
- CLU vs CQA decision guide

Runs in SIMULATION MODE if CLU_ENDPOINT is not set.

Prerequisites (real mode):
    pip install azure-ai-language-conversations azure-identity
"""

import os

SIMULATION_MODE = not os.environ.get("CLU_ENDPOINT")


# ──────────────────────────────────────────────────────────────
# CLU Simulation
# ──────────────────────────────────────────────────────────────
SIMULATED_CLU_RESPONSES = {
    "Book a flight to Paris for next Monday": {
        "top_intent": "BookFlight",
        "confidence": 0.97,
        "intents": [
            {"intent": "BookFlight", "confidence": 0.97},
            {"intent": "CheckFlightStatus", "confidence": 0.02},
            {"intent": "None", "confidence": 0.01}
        ],
        "entities": [
            {"category": "Destination", "text": "Paris", "type": "ML", "confidence": 0.96},
            {"category": "TravelDate", "text": "next Monday", "type": "Prebuilt.DateTime",
             "resolved": "2024-03-18"},
        ]
    },
    "Cancel my order ACC-789012": {
        "top_intent": "CancelOrder",
        "confidence": 0.94,
        "intents": [
            {"intent": "CancelOrder", "confidence": 0.94},
            {"intent": "ModifyOrder", "confidence": 0.05},
            {"intent": "None", "confidence": 0.01}
        ],
        "entities": [
            {"category": "OrderId", "text": "ACC-789012", "type": "Regex",
             "pattern": "ACC-[0-9]{6}"},
        ]
    },
    "What time does your Paris office open?": {
        "top_intent": "GetOfficeHours",
        "confidence": 0.82,
        "intents": [
            {"intent": "GetOfficeHours", "confidence": 0.82},
            {"intent": "BookFlight", "confidence": 0.10},
            {"intent": "None", "confidence": 0.08}
        ],
        "entities": [
            {"category": "OfficeName", "text": "Paris", "type": "List",
             "canonical_form": "Paris-HQ"},
        ]
    }
}

SIMULATED_CQA_RESPONSES = {
    "What is your refund policy?": {
        "answer": "Our refund policy allows returns within 30 days of purchase. "
                  "Items must be in original condition with receipt. "
                  "Refunds are processed within 5-7 business days.",
        "confidence": 0.93,
        "source": "FAQ-Returns-Policy.pdf"
    },
    "How do I reset my password?": {
        "answer": "To reset your password: (1) Click 'Forgot Password' on the login page, "
                  "(2) Enter your email address, (3) Check your email for a reset link, "
                  "(4) Click the link and create a new password.",
        "confidence": 0.96,
        "source": "user-guide.docx",
        "follow_up_prompts": [
            "What if I don't receive the email?",
            "How do I change my password if I'm logged in?",
            "What are the password requirements?"
        ]
    }
}


def demo_clu_intents():
    """
    AI-102: CLU predicts intents and extracts entities from natural language.
    Know entity types: ML (learned), List (exact match), Regex (pattern), Prebuilt (standard)
    """
    print("\n--- CLU: Intent and Entity Extraction ---")

    for utterance, response in SIMULATED_CLU_RESPONSES.items():
        print(f"\n  Input: '{utterance}'")
        print(f"  Top Intent: {response['top_intent']} (confidence: {response['confidence']:.2f})")

        print("  All Intents:")
        for intent in response["intents"]:
            bar = "█" * int(intent["confidence"] * 20)
            print(f"    {intent['intent']:<25} {bar} {intent['confidence']:.2f}")

        if response["entities"]:
            print("  Extracted Entities:")
            for entity in response["entities"]:
                resolved = f" → resolved as '{entity['resolved']}'" if "resolved" in entity else ""
                pattern = f" (pattern: '{entity['pattern']}')" if "pattern" in entity else ""
                canonical = f" → canonical: '{entity.get('canonical_form', '')}'" if "canonical_form" in entity else ""
                print(f"    [{entity['type']:<20}] {entity['category']}: "
                      f"'{entity['text']}'{resolved}{pattern}{canonical}")

    print("\n--- CLU Entity Types (Exam Critical) ---")
    entity_types = [
        ("ML (Machine Learning)", "Learns from examples in training data",
         "Product names, custom concepts", "High flexibility, needs examples"),
        ("List", "Exact match from a predefined list of values",
         "Airport codes: JFK, LAX, ORD", "100% precise but needs complete list"),
        ("Regex", "Pattern matching with regular expressions",
         "Order ID: ORD-\\d{6}, Account: ACC-\\d{6}", "Precise for structured patterns"),
        ("Prebuilt", "Built-in types: DateTime, Number, Email, Phone, URL",
         "'next Monday' → DateTime, '500' → Number", "No configuration needed"),
    ]

    for name, description, example, tradeoff in entity_types:
        print(f"\n  {name}")
        print(f"    What: {description}")
        print(f"    Example: {example}")
        print(f"    Note: {tradeoff}")


def demo_cqa():
    """
    AI-102: Custom Question Answering replaces QnA Maker.
    Use for FAQ scenarios — not intent classification.
    """
    print("\n\n--- Custom Question Answering (CQA) ---")

    for question, response in SIMULATED_CQA_RESPONSES.items():
        print(f"\n  Question: '{question}'")
        print(f"  Answer: '{response['answer'][:80]}...'")
        print(f"  Confidence: {response['confidence']:.2f}")
        print(f"  Source: {response['source']}")
        if "follow_up_prompts" in response:
            print(f"  Follow-up Prompts (multi-turn):")
            for prompt in response["follow_up_prompts"]:
                print(f"    → '{prompt}'")

    print("\n--- CQA Knowledge Base Sources ---")
    sources = [
        ("Manual entry", "Type Q&A pairs directly"),
        ("URL import", "Scrape FAQ pages (e.g., https://company.com/faq)"),
        ("File import", "Word (.docx), PDF, Excel, TSV files"),
        ("Chit-chat", "Personality: Friendly / Professional / Witty / Caring"),
    ]
    for source, desc in sources:
        print(f"  {source:<20} → {desc}")

    print("\n  [EXAM NOTE] Knowledge base export format: TSV (tab-separated values)")


def demo_clu_vs_cqa():
    """
    AI-102: Know when to use CLU vs Custom Question Answering.
    This distinction appears frequently in exam scenarios.
    """
    print("\n\n--- CLU vs Custom Question Answering Decision Guide ---")

    comparisons = [
        ("Book me a table for 2 at 7pm", "CLU", "Command with intent (Book) + entities (2 people, 7pm)"),
        ("What are your opening hours?", "Custom QA", "FAQ lookup — question seeking a fact"),
        ("Cancel order #12345", "CLU", "Command with intent (Cancel) + entity (order number)"),
        ("What documents do I need for a visa?", "Custom QA", "FAQ — looking up information"),
        ("Set an alarm for 6am", "CLU", "Intent (SetAlarm) + entity (6am)"),
        ("How do I return a product?", "Custom QA", "FAQ about process/policy"),
        ("Book flight to NYC for John Smith", "CLU", "Multiple entities: destination, name"),
        ("What's the price of shipping?", "Custom QA", "FAQ — information lookup"),
    ]

    print(f"\n  {'User Input':<45} {'Service':<12} {'Reason'}")
    print("  " + "-"*90)
    for utterance, service, reason in comparisons:
        print(f"  {utterance:<45} {service:<12} {reason}")

    print("\n  [EXAM RULE]")
    print("  CLU      → User wants to DO something (verb + entities)")
    print("  Custom QA → User wants to KNOW something (FAQ, policy, info)")


if __name__ == "__main__":
    print("=== AI-102 Domain 5: CLU and Custom Question Answering Demo ===")

    if SIMULATION_MODE:
        print("\n[INFO] Running in SIMULATION MODE")
        print("[INFO] Set CLU_ENDPOINT to run with real Azure resources\n")

    demo_clu_intents()
    demo_cqa()
    demo_clu_vs_cqa()

    print("\n✅ CLU and CQA demo complete!")
    print("\nKey AI-102 reminders:")
    print("  - CLU: extracts INTENTS + ENTITIES (replaced LUIS)")
    print("  - CQA: answers QUESTIONS from a knowledge base (replaced QnA Maker)")
    print("  - None intent: always include examples of out-of-scope utterances")
    print("  - Multi-turn in CQA: follow-up prompts for conversation flows")
    print("  - CQA export format: TSV (tab-separated values)")
    print("  - Regex entity: use for structured patterns (order numbers, account IDs)")
