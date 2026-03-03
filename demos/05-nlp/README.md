# Demo: Domain 5 — Implement NLP Solutions

## What This Demo Covers

### `/language/demo_language.py`
- Sentiment analysis with opinion mining
- Named Entity Recognition (NER)
- PII detection and redaction
- Language detection

### `/speech/demo_speech.py`
- Speech-to-text (STT)
- Text-to-speech with SSML
- Speech translation

### `/clu/demo_clu.py`
- CLU intent + entity extraction
- Custom Question Answering
- CLU vs Custom QA decision guide

## Running Without Azure (All scripts run in simulation mode)

```bash
python language/demo_language.py
python speech/demo_speech.py
python clu/demo_clu.py
```

## Running With Azure

```bash
pip install azure-ai-textanalytics azure-cognitiveservices-speech azure-identity

export LANGUAGE_ENDPOINT="https://your-service.cognitiveservices.azure.com"
export SPEECH_KEY="your-speech-key"
export SPEECH_REGION="eastus"
export CLU_ENDPOINT="https://your-clu.cognitiveservices.azure.com"
```

## Quick Reference: Which NLP Service?

| User Input | Need | Service |
|------------|------|---------|
| "I'm so happy with this product!" | Sentiment | Azure AI Language |
| "Book a flight to Paris for Monday" | Intent + entities | CLU |
| "What are your store hours?" | FAQ lookup | Custom Question Answering |
| "Translate this to French" | Translation | Azure Translator |
| Voice audio file | Transcription | Azure Speech STT |
| Text to be spoken | Audio output | Azure Speech TTS |
| "Patient DOB: 1985-03-12" | Remove PII | Azure AI Language PII Detection |
