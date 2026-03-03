"""
AI-102 Domain 5 Demo: Azure Speech Service
-------------------------------------------
Demonstrates:
- Speech-to-Text (STT) with batch and real-time modes
- Text-to-Speech (TTS) with SSML customization
- Speech Translation (speech-to-text in another language)
- Intent Recognition with CLU integration
- Custom Speech concepts

Runs in SIMULATION MODE if SPEECH_KEY is not set.

Prerequisites (real mode):
    pip install azure-cognitiveservices-speech

Environment variables:
    SPEECH_KEY=your-speech-subscription-key
    SPEECH_REGION=eastus
"""

import os

SIMULATION_MODE = not os.environ.get("SPEECH_KEY")


# ──────────────────────────────────────────────────────────────
# 1. Speech-to-Text Simulation
# ──────────────────────────────────────────────────────────────
def demo_speech_to_text():
    """
    AI-102: Know the difference between:
    - Real-time STT: streaming audio, immediate results
    - Batch transcription: process audio files asynchronously (large files)
    """
    print("\n--- Speech-to-Text (STT) ---")

    if SIMULATION_MODE:
        print("\n  [SIMULATION] Transcribing: customer_call_recording.wav")
        print("  Language: en-US")
        print()

        simulated_transcript = {
            "text": "Hello, I'm calling about my order number ACC dash seven eight nine zero "
                    "one two. I haven't received it yet and it's been two weeks.",
            "confidence": 0.94,
            "duration": "8.5 seconds",
            "words": [
                {"word": "Hello", "offset": "0.1s", "confidence": 0.99},
                {"word": "I'm", "offset": "0.5s", "confidence": 0.97},
                {"word": "calling", "offset": "0.8s", "confidence": 0.96},
                {"word": "order", "offset": "1.9s", "confidence": 0.98},
                {"word": "ACC-789012", "offset": "2.8s", "confidence": 0.62},  # Domain term - lower
            ]
        }

        print(f"  Transcription: '{simulated_transcript['text']}'")
        print(f"  Confidence: {simulated_transcript['confidence']:.2f}")
        print(f"  Duration: {simulated_transcript['duration']}")
        print("\n  Word-level details (showing key words):")
        for word in simulated_transcript["words"]:
            status = "✅" if word["confidence"] >= 0.80 else "⚠️  LOW"
            print(f"    [{word['offset']:>6}] {word['word']:<20} {status} ({word['confidence']:.2f})")

        print("\n  [EXAM NOTE] Low confidence on 'ACC-789012' — domain-specific term")
        print("  [EXAM NOTE] Fix: Custom Speech model trained on order number patterns")
        return

    # Real Azure mode
    import azure.cognitiveservices.speech as speechsdk

    speech_config = speechsdk.SpeechConfig(
        subscription=os.environ["SPEECH_KEY"],
        region=os.environ["SPEECH_REGION"]
    )
    speech_config.speech_recognition_language = "en-US"

    # Real-time from microphone
    recognizer = speechsdk.SpeechRecognizer(speech_config)
    print("  Listening... (speak into microphone)")
    result = recognizer.recognize_once()

    if result.reason == speechsdk.ResultReason.RecognizedSpeech:
        print(f"  Transcribed: '{result.text}'")
    elif result.reason == speechsdk.ResultReason.NoMatch:
        print("  No speech detected.")


# ──────────────────────────────────────────────────────────────
# 2. Text-to-Speech with SSML
# ──────────────────────────────────────────────────────────────
def demo_text_to_speech():
    """
    AI-102: Know SSML elements and when to use TTS vs Custom Neural Voice.

    SSML (Speech Synthesis Markup Language) = XML for speech control:
    - <voice> — select voice
    - <break> — insert pause
    - <emphasis> — stress a word
    - <say-as> — control pronunciation (dates, numbers, currency, telephone)
    - <prosody> — control rate, pitch, volume
    - <sub alias=""> — substitute pronunciation (abbreviations)
    """
    print("\n--- Text-to-Speech with SSML ---")

    # SSML example covering exam-tested elements
    ssml_example = """<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
    <voice name="en-US-AriaNeural">
        Welcome to the Azure AI services portal.
        <break time="500ms"/>
        Your account balance is
        <say-as interpret-as="currency" language="en-US">$1,234.56</say-as>.
        <break time="300ms"/>
        Your support case number is
        <say-as interpret-as="spell-out">CSS</say-as>
        dash
        <say-as interpret-as="digits">789012</say-as>.
        <break time="500ms"/>
        <emphasis level="strong">Important</emphasis>:
        Your subscription expires on
        <say-as interpret-as="date" format="mdy">03/15/2024</say-as>.
        <prosody rate="slow" pitch="+5%">
            Please review and renew before this date.
        </prosody>
    </voice>
</speak>"""

    print("\n  SSML Example (controls speech output):")
    print(ssml_example)

    print("\n  SSML Element Reference (Exam Tested):")
    ssml_elements = [
        ("<break time='500ms'/>", "Insert pause of 500 milliseconds"),
        ("<say-as interpret-as='currency'>", "Reads numbers as currency: '$1234' → 'one thousand dollars'"),
        ("<say-as interpret-as='telephone'>", "Reads phone numbers digit-by-digit"),
        ("<say-as interpret-as='spell-out'>", "Spells out each character: 'CSS' → 'C-S-S'"),
        ("<say-as interpret-as='digits'>", "Reads each digit: '789' → 'seven eight nine'"),
        ("<say-as interpret-as='date' format='mdy'>", "Reads date naturally: '03/15/2024' → 'March 15th 2024'"),
        ("<emphasis level='strong'>", "Emphasize a word or phrase"),
        ("<prosody rate='slow' pitch='+5%'>", "Control speaking rate and pitch"),
        ("<sub alias='year over year'>YoY</sub>", "Replace text with pronunciation"),
        ("<voice name='en-US-AriaNeural'>", "Select a specific neural voice"),
    ]

    for element, description in ssml_elements:
        print(f"    {element:<55} → {description}")

    print("\n  [EXAM NOTE] SSML requires speechsdk.speak_ssml_async() not speak_text_async()")
    print("  [EXAM NOTE] Custom Neural Voice = train a BRAND-SPECIFIC voice (different from SSML)")


# ──────────────────────────────────────────────────────────────
# 3. Speech Translation
# ──────────────────────────────────────────────────────────────
def demo_speech_translation():
    """
    AI-102: Speech Translation converts spoken audio to text in a DIFFERENT language.
    This is a single API call — not STT + Translate as two separate steps.
    """
    print("\n--- Speech Translation ---")

    simulated_translation = {
        "source_language": "en-US",
        "source_text": "Good morning, this is your daily status report.",
        "translations": {
            "fr": "Bonjour, voici votre rapport de statut quotidien.",
            "de": "Guten Morgen, dies ist Ihr täglicher Statusbericht.",
            "ja": "おはようございます。本日のステータスレポートです。"
        }
    }

    print(f"\n  Input (spoken audio in {simulated_translation['source_language']}):")
    print(f"  '{simulated_translation['source_text']}'")
    print("\n  Translations (one API call — not STT + Translate):")
    for lang, text in simulated_translation["translations"].items():
        print(f"    [{lang}] {text}")

    print("\n  [EXAM DISTINCTION]")
    print("  Azure Speech Translation: Audio → Text (different language) — real-time")
    print("  Azure Translator:         Text  → Text (different language) — text input")
    print("  [EXAM RULE] 'Translate spoken English to French text' = Speech Translation")
    print("  [EXAM RULE] 'Translate text documents'               = Azure Translator")


# ──────────────────────────────────────────────────────────────
# 4. Custom Speech Overview
# ──────────────────────────────────────────────────────────────
def demo_custom_speech():
    """
    AI-102: When and why to use Custom Speech.
    """
    print("\n--- Custom Speech ---")

    use_cases = [
        ("Medical transcription", "Anatomical terms, drug names, procedure codes"),
        ("Legal transcription", "Legal terminology, case numbers, jurisdictions"),
        ("Industrial/technical", "Product codes, machine names, technical jargon"),
        ("Noisy environments", "Factory floor, call center with background noise"),
        ("Specific accents", "Regional dialects not well-represented in base model"),
        ("Domain abbreviations", "Company-specific acronyms (MSFT, COGS, SLA)"),
    ]

    print("\n  When to use Custom Speech training:")
    for use_case, reason in use_cases:
        print(f"    {use_case:<30} → {reason}")

    print("\n  Training Data Requirements:")
    training_data = [
        ("Audio + Transcripts", "Pairs of .wav files with accurate text transcripts",
         "Primary training data; more = better accuracy"),
        ("Plain Text", "Text with domain vocabulary (no audio needed)",
         "Adapts language model to your domain's vocabulary patterns"),
        ("Pronunciation Dictionary", "Custom word → phoneme mappings",
         "For unusual proper nouns: 'Contoso' → 'kon-TOH-so'"),
    ]
    for data_type, description, benefit in training_data:
        print(f"\n    {data_type}:")
        print(f"      What: {description}")
        print(f"      Why:  {benefit}")

    print("\n  [EXAM RULE] Poor accuracy on domain terms → Custom Speech (not just confidence threshold)")
    print("  [EXAM RULE] Poor accuracy in noisy environment → Custom Speech acoustic model")


# ──────────────────────────────────────────────────────────────
# Main
# ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=== AI-102 Domain 5: Azure Speech Service Demo ===")

    if SIMULATION_MODE:
        print("\n[INFO] Running in SIMULATION MODE")
        print("[INFO] Set SPEECH_KEY and SPEECH_REGION to run with real Azure\n")

    demo_speech_to_text()
    demo_text_to_speech()
    demo_speech_translation()
    demo_custom_speech()

    print("\n✅ Speech demo complete!")
    print("\nKey AI-102 reminders:")
    print("  - SSML = XML for controlling speech output (pauses, emphasis, pronunciation)")
    print("  - Speech Translation = audio → text in different language (single call)")
    print("  - Custom Speech = improve accuracy for domain-specific terms/accents")
    print("  - Intent Recognition = Speech STT + CLU in one pipeline")
    print("  - Keyword Recognition = detect specific wake word (IoT/edge scenarios)")
    print("  - Use speak_ssml_async() for SSML, not speak_text_async()")
