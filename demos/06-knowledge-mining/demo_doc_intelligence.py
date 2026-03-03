"""
AI-102 Domain 6 Demo: Azure Document Intelligence
--------------------------------------------------
Demonstrates:
- Prebuilt models: Invoice, Receipt, Layout
- Custom model types: Template vs Neural vs Composed
- Training workflow concepts
- Analyzing documents

Runs in SIMULATION MODE if DOC_INTELLIGENCE_ENDPOINT is not set.

Prerequisites (real mode):
    pip install azure-ai-formrecognizer azure-identity

Environment variables:
    DOC_INTELLIGENCE_ENDPOINT=https://your-docint.cognitiveservices.azure.com
"""

import os
import json

SIMULATION_MODE = not os.environ.get("DOC_INTELLIGENCE_ENDPOINT")


# ──────────────────────────────────────────────────────────────
# Simulated Extraction Results
# ──────────────────────────────────────────────────────────────
SIMULATED_INVOICE = {
    "model": "prebuilt-invoice",
    "fields": {
        "VendorName": {"value": "Contoso Electronics Ltd.", "confidence": 0.99},
        "VendorAddress": {"value": "123 Tech Street, Seattle, WA 98101", "confidence": 0.97},
        "CustomerName": {"value": "Fabrikam Corporation", "confidence": 0.98},
        "InvoiceId": {"value": "INV-2024-005678", "confidence": 0.99},
        "InvoiceDate": {"value": "2024-03-15", "confidence": 0.98},
        "DueDate": {"value": "2024-04-15", "confidence": 0.97},
        "SubTotal": {"value": "$8,450.00", "confidence": 0.99},
        "TotalTax": {"value": "$676.00", "confidence": 0.98},
        "InvoiceTotal": {"value": "$9,126.00", "confidence": 0.99}
    },
    "line_items": [
        {"description": "Azure AI Services License (1yr)", "quantity": 5,
         "unit_price": "$1,200.00", "amount": "$6,000.00"},
        {"description": "Professional Services", "quantity": 10,
         "unit_price": "$245.00", "amount": "$2,450.00"}
    ]
}

SIMULATED_CUSTOM_RESULT = {
    "model": "custom-neural-expense-model",
    "confidence": 0.94,
    "fields": {
        "EmployeeName": {"value": "Sarah Johnson", "confidence": 0.97},
        "EmployeeId": {"value": "EMP-10234", "confidence": 0.96},
        "Department": {"value": "Engineering", "confidence": 0.95},
        "ExpenseDate": {"value": "2024-03-10", "confidence": 0.98},
        "TotalAmount": {"value": "$342.50", "confidence": 0.99},
        "ApprovalStatus": {"value": "Pending", "confidence": 0.92},
        "ExpenseCategory": {"value": "Travel", "confidence": 0.94}
    }
}


def demo_prebuilt_models():
    """
    AI-102: Know the prebuilt models and when to use each.
    """
    print("\n--- Prebuilt Document Intelligence Models ---")

    prebuilt_models = [
        ("prebuilt-invoice", "Vendor, items, total, tax, due date", "Accounts payable automation"),
        ("prebuilt-receipt", "Merchant, items, subtotal, date, payment", "Expense management"),
        ("prebuilt-idDocument", "Name, DOB, ID number, expiry, nationality", "KYC / identity verification"),
        ("prebuilt-businessCard", "Name, company, phone, email, address", "Contact import"),
        ("prebuilt-layout", "Tables, paragraphs, reading order, page structure", "Document structure analysis"),
        ("prebuilt-document", "Key-value pairs from any document", "Generic structured extraction"),
        ("prebuilt-contract", "Parties, obligations, payment terms, dates", "Legal review automation"),
        ("prebuilt-healthInsuranceCard", "Member name, plan, group number, dates", "Healthcare admin"),
        ("prebuilt-w2", "Employee info, wages, withholding, tax year", "Tax processing"),
    ]

    print(f"\n  {'Model ID':<35} {'Extracts':<45} Use Case")
    print("  " + "-"*110)
    for model_id, extracts, use_case in prebuilt_models:
        print(f"  {model_id:<35} {extracts:<45} {use_case}")

    print("\n  [EXAM RULE] Don't train a model if a prebuilt model covers your document type")
    print("  [EXAM RULE] 'Extract invoice fields' → prebuilt-invoice (no training needed!)")

    # Show simulated invoice extraction
    print("\n--- Simulated Invoice Extraction (prebuilt-invoice) ---")
    print("\n  [INPUT] invoice.pdf")
    print("  [OUTPUT] Extracted Fields:")
    for field, data in SIMULATED_INVOICE["fields"].items():
        print(f"    {field:<25} {data['value']:<35} confidence: {data['confidence']:.2f}")

    print("\n  Line Items:")
    for item in SIMULATED_INVOICE["line_items"]:
        print(f"    {item['description']:<40} Qty: {item['quantity']}  "
              f"Unit: {item['unit_price']}  Amount: {item['amount']}")


def demo_custom_model_types():
    """
    AI-102: Know when to use Template vs Neural vs Composed.
    This is a frequent exam decision point.
    """
    print("\n\n--- Custom Model Types Decision Guide ---")

    print("""
  ┌─────────────────────────────────────────────────────────────────┐
  │         DOCUMENT INTELLIGENCE MODEL SELECTION                   │
  │                                                                 │
  │  Does a prebuilt model work for your document type?             │
  │         │                                                       │
  │    YES  │  NO                                                   │
  │    ▼    │  ▼                                                    │
  │  Use    │  Is the document layout ALWAYS the same?              │
  │prebuilt │  (same field positions, same structure)               │
  │         │    │                                                  │
  │         │  YES → Custom TEMPLATE Model                          │
  │         │    ↓  (fixed-position forms)                          │
  │         │                                                       │
  │         │  NO → Does layout VARY across documents?              │
  │         │    │                                                  │
  │         │  YES → Custom NEURAL Model                            │
  │         │    ↓  (variable layouts, flexible)                    │
  │         │                                                       │
  │         │  Do you have MULTIPLE document types mixed together?  │
  │         │  YES → COMPOSED Model (routes to best sub-model)      │
  └─────────────────────────────────────────────────────────────────┘
    """)

    model_details = [
        {
            "name": "Custom Template Model",
            "build_mode": "'template'",
            "best_for": "Forms with fixed, consistent layout (same field positions always)",
            "examples": "Government forms, standardized surveys, company-specific order forms",
            "training_data": "5+ labeled samples per field per layout variation",
            "exam_scenario": "Medical intake form always has the same 20 fields in same positions"
        },
        {
            "name": "Custom Neural Model",
            "build_mode": "'neural'",
            "best_for": "Documents where layout varies (invoices from different vendors)",
            "examples": "Vendor invoices, insurance claims, contracts from different law firms",
            "training_data": "10+ labeled samples per document type (more = better)",
            "exam_scenario": "Invoices from 200 vendors each with different layouts"
        },
        {
            "name": "Composed Model",
            "build_mode": "N/A (combine existing published models)",
            "best_for": "Single API call that routes to best model for mixed document types",
            "examples": "Mixed receipts + invoices + contracts in one pipeline",
            "training_data": "Component models must be PUBLISHED before composing",
            "exam_scenario": "Process any financial document regardless of type"
        }
    ]

    for model in model_details:
        print(f"  {model['name']}:")
        print(f"    Build mode:      {model['build_mode']}")
        print(f"    Best for:        {model['best_for']}")
        print(f"    Examples:        {model['examples']}")
        print(f"    Training data:   {model['training_data']}")
        print(f"    Exam scenario:   {model['exam_scenario']}")
        print()


def demo_training_workflow():
    """
    AI-102: Understand the custom model training workflow.
    """
    print("--- Custom Model Training Workflow ---")

    print("""
  Step 1: Prepare training data in Azure Blob Storage
    → Upload labeled documents (FOTT tool or Azure portal)
    → Each document needs field annotations (bounding boxes + field names)
    → Minimum: 5 samples (template), 10+ samples (neural)
    → More samples = better accuracy

  Step 2: Build (train) the model
    → SDK: begin_build_document_model(build_mode="template"|"neural", ...)
    → Training runs asynchronously (use poller)
    → Returns model_id when complete

  Step 3: Evaluate
    → Test with documents NOT in training set
    → Check field confidence scores
    → Target: confidence > 0.80 for production use

  Step 4: Publish (for use in composed models or production)
    → SDK: copy_model_to(target_resource_id=...)
    → Optionally: copy to production resource

  Step 5: Analyze documents
    → SDK: begin_analyze_document(model_id, document_stream)
    → Returns extracted fields with confidence scores
    """)

    # Show simulated custom model result
    print("  [SIMULATION] Custom Neural Model Result:")
    print(f"  Model: {SIMULATED_CUSTOM_RESULT['model']}")
    print(f"  Overall Confidence: {SIMULATED_CUSTOM_RESULT['confidence']:.2f}")
    for field, data in SIMULATED_CUSTOM_RESULT["fields"].items():
        status = "✅" if data["confidence"] >= 0.90 else "⚠️ "
        print(f"    {status} {field:<20} '{data['value']}'  ({data['confidence']:.2f})")

    print("\n  [EXAM NOTE] Composed model requires ALL component models to be PUBLISHED first")
    print("  [EXAM NOTE] Template model = consistent layout; Neural model = variable layout")


def demo_composed_model():
    """Demonstrate composed model concept."""
    print("\n--- Composed Model (Multiple Document Types) ---")

    print("""
  Composed Model: "financial-documents-model"
  ├── model-invoices-v2    (published ✅)
  ├── model-receipts-v1    (published ✅)
  └── model-contracts-v3   (published ✅)

  How it works:
  1. Submit ANY document to the composed model
  2. Document Intelligence runs the document against all sub-models
  3. The sub-model with highest confidence "wins"
  4. Returns: extracted fields + which sub-model was used

  [EXAM NOTE] Composed model = automatic routing + single API call
  [EXAM GOTCHA] You CANNOT compose unpublished models!
    """)


if __name__ == "__main__":
    print("=== AI-102 Domain 6: Document Intelligence Demo ===")

    if SIMULATION_MODE:
        print("\n[INFO] Running in SIMULATION MODE")
        print("[INFO] Set DOC_INTELLIGENCE_ENDPOINT to run with real Azure resources\n")

    demo_prebuilt_models()
    demo_custom_model_types()
    demo_training_workflow()
    demo_composed_model()

    print("\n✅ Document Intelligence demo complete!")
    print("\nKey AI-102 reminders:")
    print("  - Prebuilt models: Invoice, Receipt, ID, Layout, Contract (no training needed)")
    print("  - Template model: fixed layout; Neural model: variable layout")
    print("  - Composed model: combines PUBLISHED models, auto-routes documents")
    print("  - Training data: 5+ samples (template), 10+ samples (neural)")
    print("  - Confidence < 0.80 → add more labeled training samples")
