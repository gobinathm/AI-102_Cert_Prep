"""
AI-102 Domain 5 Demo: Azure AI Language Service
------------------------------------------------
Demonstrates:
- Sentiment analysis with opinion mining
- Named Entity Recognition (NER)
- PII detection and text redaction
- Language detection
- Key phrase extraction

Runs in SIMULATION MODE if LANGUAGE_ENDPOINT is not set.

Prerequisites (real mode):
    pip install azure-ai-textanalytics azure-identity
"""

import os

SIMULATION_MODE = not os.environ.get("LANGUAGE_ENDPOINT")

# Sample documents for analysis
SAMPLE_DOCS = [
    "I love this laptop! The battery life is excellent but the keyboard is a bit stiff.",
    "Contact John Smith at john.smith@contoso.com or 555-867-5309 for support.",
    "Le service était absolument fantastique, je reviendrai certainement.",
    "The product quality has seriously declined in the past year. Very disappointed.",
]


def simulate_language_analysis():
    """Simulate Azure AI Language responses for study purposes."""

    print("\n--- Sentiment Analysis with Opinion Mining ---")
    simulated_sentiment = [
        {
            "text": SAMPLE_DOCS[0],
            "sentiment": "mixed",
            "scores": {"positive": 0.72, "neutral": 0.15, "negative": 0.13},
            "opinions": [
                {"target": "battery life", "sentiment": "positive", "assessments": ["excellent"]},
                {"target": "keyboard", "sentiment": "negative", "assessments": ["stiff"]}
            ]
        },
        {
            "text": SAMPLE_DOCS[3],
            "sentiment": "negative",
            "scores": {"positive": 0.02, "neutral": 0.04, "negative": 0.94},
            "opinions": [
                {"target": "product quality", "sentiment": "negative",
                 "assessments": ["declined", "very disappointed"]}
            ]
        }
    ]

    for doc in simulated_sentiment:
        print(f"\n  Text: '{doc['text'][:60]}...'")
        print(f"  Overall Sentiment: {doc['sentiment'].upper()}")
        scores = doc['scores']
        print(f"  Scores: +{scores['positive']:.2f} ~{scores['neutral']:.2f} -{scores['negative']:.2f}")
        for opinion in doc.get("opinions", []):
            print(f"  Opinion Mining: '{opinion['target']}' is {opinion['sentiment']} "
                  f"({', '.join(opinion['assessments'])})")

    print("\n  [EXAM NOTE] Opinion mining = show_opinion_mining=True parameter")
    print("  [EXAM NOTE] Returns ASPECT-level sentiment, not just document-level")

    print("\n--- Named Entity Recognition (NER) ---")
    simulated_ner = {
        "text": "Microsoft CEO Satya Nadella announced Azure AI services in Seattle on March 15, 2024.",
        "entities": [
            {"text": "Microsoft", "category": "Organization", "confidence": 0.99},
            {"text": "Satya Nadella", "category": "Person", "confidence": 0.98},
            {"text": "Azure AI services", "category": "Product", "confidence": 0.92},
            {"text": "Seattle", "category": "Location", "confidence": 0.97},
            {"text": "March 15, 2024", "category": "DateTime", "confidence": 0.96}
        ]
    }

    print(f"\n  Text: '{simulated_ner['text']}'")
    print("  Recognized Entities:")
    for entity in simulated_ner["entities"]:
        print(f"    [{entity['category']:<15}] '{entity['text']}' "
              f"(confidence: {entity['confidence']:.2f})")

    print("\n--- PII Detection and Redaction ---")
    simulated_pii = {
        "text": SAMPLE_DOCS[1],
        "redacted_text": "Contact *** *** at *** or *** for support.",
        "entities": [
            {"text": "John Smith", "category": "Person", "subcategory": "Full Name"},
            {"text": "john.smith@contoso.com", "category": "Email"},
            {"text": "555-867-5309", "category": "PhoneNumber"}
        ]
    }

    print(f"\n  Original: '{simulated_pii['text']}'")
    print(f"  Redacted: '{simulated_pii['redacted_text']}'")
    print("  PII Found:")
    for entity in simulated_pii["entities"]:
        print(f"    [{entity['category']:<15}] '{entity['text']}'")

    print("\n  [EXAM KEY FEATURE] PII Detection returns TWO things:")
    print("  1. List of PII entities found (category, subcategory, confidence)")
    print("  2. Redacted text — original text with PII replaced by ***")
    print("  [EXAM USE CASE] Remove PII before storing data for AI training")

    print("\n--- Language Detection ---")
    simulated_langs = [
        {"text": "This is an English sentence.", "language": "English", "iso": "en", "confidence": 1.0},
        {"text": "Le service était fantastique.", "language": "French", "iso": "fr", "confidence": 0.99},
        {"text": "Das Produkt ist ausgezeichnet.", "language": "German", "iso": "de", "confidence": 0.99},
    ]

    for item in simulated_langs:
        print(f"  '{item['text'][:40]}'")
        print(f"    → {item['language']} ({item['iso']}) confidence: {item['confidence']:.2f}")

    print("\n  [EXAM NOTE] Language Detection supports 120+ languages")
    print("  [EXAM USE CASE] Route multilingual content to language-specific pipelines")


def run_real_language_analysis():
    """Run with real Azure AI Language service."""
    from azure.ai.textanalytics import TextAnalyticsClient
    from azure.identity import DefaultAzureCredential

    client = TextAnalyticsClient(
        endpoint=os.environ["LANGUAGE_ENDPOINT"],
        credential=DefaultAzureCredential()
    )

    print("\n--- Real Sentiment Analysis ---")
    results = client.analyze_sentiment(SAMPLE_DOCS[:2], show_opinion_mining=True)
    for doc in results:
        if not doc.is_error:
            print(f"  Sentiment: {doc.sentiment}")
            for sentence in doc.sentences:
                for opinion in sentence.mined_opinions:
                    print(f"    Opinion: {opinion.target.text} → {opinion.target.sentiment}")

    print("\n--- Real PII Detection ---")
    results = client.recognize_pii_entities(SAMPLE_DOCS[1:2])
    for doc in results:
        if not doc.is_error:
            print(f"  Redacted: {doc.redacted_text}")

    print("\n--- Real Language Detection ---")
    results = client.detect_language(SAMPLE_DOCS[2:3])
    for doc in results:
        if not doc.is_error:
            lang = doc.primary_language
            print(f"  Language: {lang.name} ({lang.iso6391_name})")


if __name__ == "__main__":
    print("=== AI-102 Domain 5: Azure AI Language Demo ===")

    if SIMULATION_MODE:
        print("\n[INFO] Running in SIMULATION MODE")
        print("[INFO] Set LANGUAGE_ENDPOINT to run with real Azure resources\n")
        simulate_language_analysis()
    else:
        run_real_language_analysis()

    print("\n✅ Language demo complete!")
    print("\nKey AI-102 reminders:")
    print("  - Opinion mining = aspect-level sentiment (add show_opinion_mining=True)")
    print("  - PII detection returns redacted_text (replaces PII with ***)")
    print("  - Language Detection: same service, different method call")
    print("  - All these are PREBUILT — no training required")
    print("  - For CUSTOM intent extraction → use CLU (see clu/demo_clu.py)")
