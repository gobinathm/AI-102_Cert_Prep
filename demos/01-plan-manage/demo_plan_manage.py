"""
AI-102 Domain 1 Demo: Plan and Manage Azure AI Solutions
---------------------------------------------------------
Demonstrates:
- Authenticating with Managed Identity (DefaultAzureCredential)
- Calling Azure AI Language service (text analysis)
- Calling Azure AI Content Safety (content moderation)

Prerequisites:
    pip install azure-ai-textanalytics azure-ai-contentsafety azure-identity

Set environment variables:
    LANGUAGE_ENDPOINT=https://your-service.cognitiveservices.azure.com
    CONTENT_SAFETY_ENDPOINT=https://your-safety.cognitiveservices.azure.com
"""

import os
from azure.identity import DefaultAzureCredential
from azure.ai.textanalytics import TextAnalyticsClient
from azure.ai.contentsafety import ContentSafetyClient
from azure.ai.contentsafety.models import AnalyzeTextOptions


def get_language_client() -> TextAnalyticsClient:
    """
    Create an authenticated Language client using Managed Identity.
    DefaultAzureCredential works with:
    - Managed Identity (production)
    - Azure CLI (local dev: az login)
    - Environment variables (CI/CD)
    """
    credential = DefaultAzureCredential()
    endpoint = os.environ["LANGUAGE_ENDPOINT"]
    return TextAnalyticsClient(endpoint=endpoint, credential=credential)


def analyze_text(client: TextAnalyticsClient, documents: list[str]) -> None:
    """Demonstrate text analysis features tested on AI-102."""

    # Sentiment analysis
    print("\n--- Sentiment Analysis ---")
    results = client.analyze_sentiment(documents, show_opinion_mining=True)
    for doc in results:
        if not doc.is_error:
            print(f"  Overall: {doc.sentiment} | "
                  f"Positive: {doc.confidence_scores.positive:.2f} | "
                  f"Negative: {doc.confidence_scores.negative:.2f}")

    # Key phrase extraction
    print("\n--- Key Phrase Extraction ---")
    results = client.extract_key_phrases(documents)
    for doc in results:
        if not doc.is_error:
            print(f"  Key phrases: {', '.join(doc.key_phrases)}")

    # Named Entity Recognition
    print("\n--- Named Entity Recognition ---")
    results = client.recognize_entities(documents)
    for doc in results:
        if not doc.is_error:
            for entity in doc.entities:
                print(f"  {entity.text} → {entity.category} (confidence: {entity.confidence_score:.2f})")

    # PII Detection (important for Responsible AI scenarios)
    print("\n--- PII Detection ---")
    results = client.recognize_pii_entities(documents)
    for doc in results:
        if not doc.is_error:
            print(f"  Redacted text: {doc.redacted_text}")
            for entity in doc.entities:
                print(f"  Found PII: {entity.text} → {entity.category}")

    # Language Detection
    print("\n--- Language Detection ---")
    results = client.detect_language(documents)
    for doc in results:
        if not doc.is_error:
            print(f"  Language: {doc.primary_language.name} "
                  f"(ISO: {doc.primary_language.iso6391_name})")


def check_content_safety(endpoint: str, text: str) -> None:
    """
    Demonstrate content moderation — Domain 1: Responsible AI
    Content Safety checks: Violence, Hate, Sexual, Self-harm
    Severity levels: 0 (Safe), 2 (Low), 4 (Medium), 6 (High)
    """
    credential = DefaultAzureCredential()
    client = ContentSafetyClient(endpoint=endpoint, credential=credential)

    print("\n--- Content Safety Analysis ---")
    request = AnalyzeTextOptions(text=text)
    response = client.analyze_text(request)

    for category in response.categories_analysis:
        status = "✅ Safe" if category.severity == 0 else f"⚠️  Severity {category.severity}"
        print(f"  {category.category}: {status}")


if __name__ == "__main__":
    # Example documents for testing
    sample_documents = [
        "I love this product! It works perfectly and the customer service was excellent.",
        "The service was terrible. I waited 3 hours and nobody helped me.",
        "Contact John Smith at john.smith@example.com or call 555-123-4567 for assistance.",
        "Le produit est de très bonne qualité.",
    ]

    # Text analysis demo
    language_endpoint = os.environ.get("LANGUAGE_ENDPOINT")
    if language_endpoint:
        client = get_language_client()
        analyze_text(client, sample_documents[:3])
    else:
        print("Set LANGUAGE_ENDPOINT environment variable to run language analysis demo")

    # Content Safety demo
    safety_endpoint = os.environ.get("CONTENT_SAFETY_ENDPOINT")
    if safety_endpoint:
        test_text = "This is a completely safe and helpful message about Azure AI services."
        check_content_safety(safety_endpoint, test_text)
    else:
        print("Set CONTENT_SAFETY_ENDPOINT environment variable to run content safety demo")

    print("\n✅ Domain 1 demo complete!")
    print("Key takeaways:")
    print("  - DefaultAzureCredential uses Managed Identity in production (no stored keys)")
    print("  - PII detection + redaction is built into Azure AI Language")
    print("  - Content Safety provides category-level harm detection with severity scores")
