# Domain 5: Implement Natural Language Processing Solutions
## Weight: 15–20%

---

## Overview

This domain covers the broadest range of services. Master the distinction between prebuilt language features (Azure AI Language), custom language models (CLU, Custom QA), speech services, and translation. All fall under the "Azure AI Language" or "Azure Speech" umbrella.

---

## 5.1 Azure AI Language — Text Analysis Features

### Prebuilt (No Training Required)

| Feature | What It Returns | Example Use Case |
|---------|----------------|-----------------|
| Language detection | Language name + ISO code + confidence | Route documents to language-specific pipelines |
| Sentiment analysis | Positive/Negative/Neutral + scores | Customer review analysis |
| Opinion mining | Aspect + sentiment pairs | "The **food** was **great** but **service** was **slow**" |
| Key phrase extraction | List of important phrases | Document summarization, indexing |
| Named Entity Recognition (NER) | Entities with category + confidence | Extract people, orgs, locations from text |
| PII detection + redaction | PII entities + redacted text | Compliance, privacy protection |
| Entity linking | Links entities to Wikipedia | Disambiguation (e.g., "Paris" = city) |
| Text summarization | Extractive or abstractive summary | Long document shortening |

### Python SDK Example

```python
from azure.ai.textanalytics import TextAnalyticsClient
from azure.identity import DefaultAzureCredential

client = TextAnalyticsClient(
    endpoint=os.environ["LANGUAGE_ENDPOINT"],
    credential=DefaultAzureCredential()
)

documents = ["I love this product! Great customer service."]

# Sentiment
result = client.analyze_sentiment(documents, show_opinion_mining=True)
for doc in result:
    print(f"Sentiment: {doc.sentiment}")  # positive/negative/neutral/mixed
    for opinion in doc.sentences[0].mined_opinions:
        print(f"  Aspect: {opinion.target.text} → {opinion.target.sentiment}")

# PII Detection
result = client.recognize_pii_entities(documents)
for doc in result:
    print(f"Redacted: {doc.redacted_text}")

# Key Phrases
result = client.extract_key_phrases(documents)
for doc in result:
    print(f"Key phrases: {doc.key_phrases}")
```

### PII Categories (Exam Favourite)

- Person names, organizations, addresses
- Email addresses, phone numbers
- National IDs, passport numbers, SSN
- Credit card numbers, bank account numbers
- Date of birth, age

**Exam rule**: "Detect and remove personal data before storing" = PII Detection + redacted text

---

## 5.2 Azure Translator in Foundry Tools

### Translation Capabilities

| Feature | Description |
|---------|-------------|
| Text translation | Translate strings (100+ language pairs) |
| Document translation | Async batch translation of Office/PDF files, preserving format |
| Transliteration | Convert script/alphabet (Arabic → Latin) |
| Language detection | Detect language of input text |
| Dictionary lookup | Literal translation with alternatives |

### Text Translation (REST / SDK)

```python
import requests, uuid, os

endpoint = "https://api.cognitive.microsofttranslator.com/translate"
headers = {
    "Ocp-Apim-Subscription-Key": os.environ["TRANSLATOR_KEY"],
    "Ocp-Apim-Subscription-Region": "eastus",
    "Content-type": "application/json",
    "X-ClientTraceId": str(uuid.uuid4())
}
body = [{"text": "Hello, how are you?"}]
params = {"api-version": "3.0", "from": "en", "to": ["fr", "de", "ja"]}

response = requests.post(endpoint, params=params, headers=headers, json=body)
translations = response.json()
for t in translations[0]["translations"]:
    print(f"{t['to']}: {t['text']}")
```

### Custom Translator

For domain-specific terminology (medical, legal, technical):
1. Create a workspace in Custom Translator portal
2. Upload **parallel corpora** (source + translated sentence pairs)
3. Train the custom model
4. Publish and deploy
5. Use with the same Translator API but reference your `category` ID

**Exam rule**: "Improve translation accuracy for specialized medical/legal terminology" = **Custom Translator**

---

## 5.3 Azure Speech in Foundry Tools

### Speech Service Capabilities

| Feature | Direction | Exam Keyword |
|---------|-----------|-------------|
| Speech-to-Text (STT) | Audio → Text | "Transcribe", "recognize speech" |
| Text-to-Speech (TTS) | Text → Audio | "Synthesize speech", "read aloud" |
| Speech translation | Audio → Text (different language) | "Translate spoken" |
| Intent recognition | Audio → Intent + entities | "Understand spoken commands" |
| Keyword recognition | Audio → Wake word detected | "Wake word", "hot word", IoT/edge |
| Custom Speech | Train on domain audio | "Improve accuracy for medical terms" |
| Custom Neural Voice | Train brand voice | "Our brand voice", "custom TTS voice" |

### Speech-to-Text (Python SDK)

```python
import azure.cognitiveservices.speech as speechsdk

speech_config = speechsdk.SpeechConfig(
    subscription=os.environ["SPEECH_KEY"],
    region=os.environ["SPEECH_REGION"]
)
speech_config.speech_recognition_language = "en-US"

audio_config = speechsdk.AudioConfig(filename="audio.wav")
recognizer = speechsdk.SpeechRecognizer(speech_config, audio_config)

result = recognizer.recognize_once()
print(f"Recognized: {result.text}")
```

### Text-to-Speech with SSML

SSML (Speech Synthesis Markup Language) lets you control voice output:

```xml
<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
    <voice name="en-US-AriaNeural">
        Welcome to <emphasis level="strong">Azure AI</emphasis>!
        <break time="500ms"/>
        Your account balance is
        <say-as interpret-as="currency" language="en-US">$1,234.56</say-as>.
        <prosody rate="slow" pitch="+5%">
            Please review your statement carefully.
        </prosody>
    </voice>
</speak>
```

**Exam gotcha**: SSML is XML — you must use it within the Speech SDK's speak_ssml() method, not speak_text().

### Speech Translation

```python
translation_config = speechsdk.translation.SpeechTranslationConfig(
    subscription=os.environ["SPEECH_KEY"],
    region=os.environ["SPEECH_REGION"]
)
translation_config.speech_recognition_language = "en-US"
translation_config.add_target_language("fr")  # Target language

translator = speechsdk.translation.TranslationRecognizer(translation_config)
result = translator.recognize_once()
print(f"Translated (fr): {result.translations['fr']}")
```

### Custom Speech

Train a custom speech model to improve accuracy for:
- Domain-specific vocabulary (medical, legal, technical terms)
- Specific accents or speaking styles
- Noisy environments

**Training data types**:
- Audio + transcript pairs
- Plain text (language model adaptation)
- Pronunciation dictionaries

---

## 5.4 CLU — Conversational Language Understanding

Replacement for LUIS. Extracts **intents** and **entities** from natural language.

### Key Concepts

| Concept | Description | Example |
|---------|-------------|---------|
| Intent | What the user wants to do | `BookFlight`, `CheckStatus` |
| Entity | Key information in the utterance | `Paris` (destination), `Monday` (date) |
| Utterance | Example user input | "I want to fly to Paris on Monday" |
| None intent | Utterances that don't match any intent | Always include None examples |

### CLU Workflow

```
1. Create a CLU project in Language Studio
       ↓
2. Define intents and add utterances (min 5 per intent)
       ↓
3. Define entities (list, ML, prebuilt types)
       ↓
4. Train the model
       ↓
5. Evaluate (precision, recall, F1 per intent)
       ↓
6. Deploy to a named deployment slot
       ↓
7. Consume via prediction endpoint
```

### Entity Types in CLU

| Type | Description | Example |
|------|-------------|---------|
| ML (learned) | Extracted from context by ML | Product names, custom entities |
| List | Exact match from a defined list | Cities, SKUs |
| Prebuilt | Built-in categories (Date, Number, Email) | "next Monday" → DatetimeV2 |
| Regex | Pattern-based extraction | Order numbers (ORD-12345) |

### CLU Prediction (Python)

```python
from azure.ai.language.conversations import ConversationAnalysisClient
from azure.core.credentials import AzureKeyCredential

client = ConversationAnalysisClient(
    endpoint=os.environ["LANGUAGE_ENDPOINT"],
    credential=AzureKeyCredential(os.environ["LANGUAGE_KEY"])
)

result = client.analyze_conversation(
    task={
        "kind": "Conversation",
        "analysisInput": {
            "conversationItem": {
                "id": "1",
                "participantId": "user1",
                "text": "Book a flight to Paris for next Monday"
            }
        },
        "parameters": {
            "projectName": "travel-bot",
            "deploymentName": "production"
        }
    }
)

prediction = result["result"]["prediction"]
print(f"Top intent: {prediction['topIntent']}")
for entity in prediction["entities"]:
    print(f"Entity: {entity['category']} = {entity['text']}")
```

---

## 5.5 Custom Question Answering

Replacement for QnA Maker. Creates a knowledge base of Q&A pairs.

### When to Use CLU vs. Custom QA

| Scenario | Use |
|----------|-----|
| "Book a table for 3 people tomorrow" | CLU (intent + entities) |
| "What are your store hours?" | Custom QA (factual lookup) |
| "Cancel my order #12345" | CLU (command with entity) |
| "What is your refund policy?" | Custom QA (FAQ) |

### Knowledge Base Sources

1. **Manual Q&A pairs** — Written directly
2. **URL import** — Scrape FAQ pages
3. **File import** — Word, PDF, TSV files
4. **Chit-chat** — Personality responses (friendly, professional, witty)

### Multi-turn Conversation

Follow-up prompts create conversation flows:

```
Q: "What are your plans?"
A: "We have three plans..."
    → Follow-up: "Tell me more about the Basic plan"
    → Follow-up: "What's included in Pro?"
    → Follow-up: "How do I upgrade?"
```

### Exam Gotchas

- **Export format**: Knowledge bases export as TSV (tab-separated)
- **Multi-language**: One knowledge base per language; or use separate language columns
- **Confidence threshold**: Default 50%; tune based on your precision/recall needs
- **Active learning**: System suggests alternate phrasings from user queries

---

## Practice Questions — Domain 5

**Q1**: A financial services company needs to extract account numbers (format: ACC-XXXXXX), dates, and client names from customer emails. The account number format is always the same pattern. What entity type should you use in CLU for account numbers?

A) ML entity
B) Prebuilt entity
C) List entity
D) Regex entity

**Answer: D** — Regex entities match consistent patterns (ACC-123456). ML entities learn from context. Prebuilt entities cover standard types (Date, Number) — not custom formats. List entities match exact terms.

---

**Q2**: A company's call center handles customer calls in English that often include medical product names with non-standard pronunciations. The speech recognition keeps misidentifying these terms. What should you implement?

A) Enable language detection in the Speech service
B) Train a Custom Speech model with domain-specific audio and transcripts
C) Increase the speech recognition confidence threshold
D) Use speech translation to convert to written text first

**Answer: B** — Custom Speech training with domain-specific audio improves recognition of specialized vocabulary and pronunciations. The other options don't address the root cause.

---

**Q3**: You are building a FAQ chatbot for an HR department. The bot should answer questions like "What is the annual leave policy?" from an existing HR policy document. No intent classification is needed. Which service is most appropriate?

A) CLU (Conversational Language Understanding)
B) Custom Question Answering
C) Azure OpenAI with fine-tuning
D) Azure AI Language NER

**Answer: B** — Custom QA is purpose-built for FAQ scenarios where you have documents with questions and answers. CLU (A) is for intent classification and entity extraction. OpenAI fine-tuning (C) is expensive overkill for a FAQ bot. NER (D) extracts entities, not answers.

---

## Related Documentation

- [Azure AI Language documentation](https://learn.microsoft.com/en-us/azure/ai-services/language-service/)
- [CLU documentation](https://learn.microsoft.com/en-us/azure/ai-services/language-service/conversational-language-understanding/)
- [Custom Question Answering](https://learn.microsoft.com/en-us/azure/ai-services/language-service/question-answering/)
- [Azure AI Speech documentation](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/)
- [Azure Translator documentation](https://learn.microsoft.com/en-us/azure/ai-services/translator/)
