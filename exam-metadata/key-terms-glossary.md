# AI-102 Key Terms Glossary

> Alphabetical reference for exam terminology. Old names → new names are marked.

---

## A

**Agent** — An AI system that autonomously receives a goal, plans a sequence of actions, executes using tools, and adjusts based on results. Unlike chatbots, agents are not reactive but goal-directed.

**Azure AI Content Safety** — A service that detects harmful content in text and images across categories: Violence, Hate, Sexual, Self-harm. Each category has 4 severity levels (0, 2, 4, 6).

**Azure AI Foundry** — See *Microsoft Foundry*.

**Azure AI Language** — Unified NLP service covering: sentiment analysis, NER, PII detection, key phrase extraction, language detection, text summarization, CLU, Custom QA.

**Azure AI Search** *(formerly Azure Cognitive Search)* — Fully managed cloud search service with AI enrichment capabilities (skillsets, cognitive skills, vector search, semantic ranking).

**Azure AI Services** *(formerly Azure Cognitive Services)* — The umbrella brand for Microsoft's AI API services.

**Azure AI Speech** — Speech services: STT, TTS, speech translation, custom speech, keyword recognition, intent recognition. Part of Foundry Tools.

**Azure AI Vision** *(formerly Computer Vision API v4+)* — Image analysis service: caption, dense captions, tags, object detection, OCR (Read API), spatial analysis. Part of Foundry Tools.

**Azure Content Understanding** — Multi-modal document processing: OCR pipelines, summarization, classification, entity extraction from documents, images, video, and audio.

**Azure Document Intelligence** *(formerly Form Recognizer)* — Extracts structured data from documents. Prebuilt models (invoice, receipt, ID, layout) and custom models (template, neural, composed).

**Azure OpenAI** — Azure-hosted version of OpenAI models (GPT-4o, DALL-E 3, Whisper, embeddings). Now called "Azure OpenAI in Foundry Models."

**Azure Translator** — Machine translation service supporting 100+ languages. Includes text translation, document translation, custom models, and transliteration.

**Azure Video Indexer** — Cloud service that extracts insights from video/audio: transcripts, topics, face detection (with approval), keywords, brand mentions, emotions.

---

## B

**Blocklist** — Custom list of banned words/phrases in Azure AI Content Safety. Added to content filters to block organization-specific terms.

**BLEU Score** — Metric for translation quality (0–100). Higher is better. Custom Translator targets 45+ for good quality.

---

## C

**CLU (Conversational Language Understanding)** *(replaced LUIS)* — Custom NLP model for intent classification and entity extraction. Created in Language Studio. Supports: ML, List, Regex, Prebuilt entity types.

**Composed Model** — Document Intelligence model type that combines multiple published custom models. Routes each document to the best sub-model automatically. Requires all component models to be published.

**Content Filter** — In Azure OpenAI, screens generated and input content by harm category (Violence, Hate, Sexual, Self-harm) with configurable severity thresholds.

**Context Window** — The maximum number of tokens a model can process at once (input + output). GPT-4o: up to 128K tokens. When conversation history exceeds this, older content is dropped.

**Custom Neural Model** — Document Intelligence model for variable-layout documents (different structure per instance). More flexible than template models.

**Custom Question Answering (CQA)** *(replaced QnA Maker)* — Knowledge base service for FAQ-style Q&A. Sources: manual pairs, URL import, file import, chit-chat. Exports as TSV format.

**Custom Speech** — Azure Speech feature allowing you to train acoustic and language models on domain-specific vocabulary and audio to improve transcription accuracy.

**Custom Template Model** — Document Intelligence model for forms with consistent, fixed layouts (same field positions always).

**Custom Translator** — Train a translation model for domain-specific terminology (medical, legal, technical) using parallel sentence corpora.

**Custom Vision** — Service for training custom image classification and object detection models. Part of Azure AI Services.

---

## D

**DALL-E 3** — Azure OpenAI image generation model. Key constraint: `n=1` per request (cannot generate multiple images in one call, unlike DALL-E 2).

**DefaultAzureCredential** — Python/C# SDK class that tries multiple authentication methods in order. Uses Managed Identity in production on Azure resources.

**Dense Captions** — Azure Vision feature generating multiple detailed captions for different regions of an image (vs. Caption which describes the whole image).

**Deployment Type** — Azure OpenAI options: Standard (shared, pay-per-call), Provisioned Throughput Unit/PTU (dedicated, predictable latency), Global Standard/Provisioned.

---

## E

**Entity** — In CLU: specific data extracted from user input (e.g., destination city, product name, date). In NER: people, organizations, locations, dates, etc. in unstructured text.

**Eula=accept** — Required environment variable when running Azure AI service containers. Container will not start without it.

---

## F

**Fine-tuning** — Training an existing model further on domain-specific data to adjust behavior, style, or tone. Creates a static knowledge snapshot. Use when style/format needs to be consistent.

**Frequency Penalty** — Azure OpenAI parameter (-2 to 2). Positive value reduces repetition of tokens already used many times. 0 = no penalty.

**F1 Score** — Harmonic mean of Precision and Recall. Used to evaluate CLU model quality per intent. F1 = 2 × (Precision × Recall) / (Precision + Recall).

---

## G

**Groundedness** — RAG evaluation metric measuring whether the response is supported by the retrieved context documents. Low groundedness = model hallucinating beyond the provided context.

**Groundedness Detection** — Azure AI Content Safety feature that verifies RAG responses cite and are supported by their source documents.

---

## H

**HITL (Human-in-the-Loop)** — Design pattern where a human must review/approve before an AI system proceeds. Important for high-stakes decisions (medical, legal, financial).

**Hybrid Search** — Azure AI Search query combining keyword (BM25) and vector (cosine similarity) search. Better recall than keyword alone, better precision than pure keyword.

---

## I

**Intent** — In CLU: what the user wants to do ("BookFlight", "CancelOrder"). The CLU model classifies the user's utterance into the closest matching intent.

**Indexer** — Azure AI Search component that crawls a data source on a schedule and processes documents through the skillset into the index.

---

## K

**Knowledge Store** — Azure AI Search feature that persists enriched document data into Azure Storage in three projection types: Object (JSON), File (binary), Table (rows).

---

## L

**Large Multimodal Model (LMM)** — AI model that accepts multiple input types (text + images). GPT-4o is Azure OpenAI's LMM.

**Layout Model** — Document Intelligence prebuilt model that extracts text, tables, paragraphs, and page structure from any document.

---

## M

**Managed Identity** — Azure authentication mechanism where an Azure resource (App Service, Container App, etc.) authenticates to other Azure services using its Azure Entra ID identity — no stored credentials.

**max_tokens** — Azure OpenAI parameter limiting the response length. Does NOT limit input; only controls output length.

**Microsoft Foundry** *(formerly Azure AI Studio)* — Unified platform for building generative AI solutions. Structure: Hub → Project → Deployments/Flows/Evaluations.

**mAP (Mean Average Precision)** — Evaluation metric for object detection models. Average of per-class AP scores. Closer to 1.0 = better.

---

## N

**NER (Named Entity Recognition)** — Azure AI Language feature that identifies and categorizes entities in text: Person, Organization, Location, DateTime, Product, etc.

**Neural Model** — See *Custom Neural Model*.

**None Intent** — Special CLU intent for utterances that don't match any defined intent. Always include training examples for the None intent to prevent false positives.

---

## O

**OCR (Optical Character Recognition)** — Read API in Azure Vision that extracts text from images. Handles both printed and handwritten text in a single call.

**OData Filter** — Azure AI Search filter syntax (`$filter=field eq 'value'`) for pre-filtering documents before search scoring.

**Orchestrator (Agent)** — In multi-agent systems, the top-level agent that receives a goal, breaks it into sub-tasks, and delegates to specialist agents.

---

## P

**PII Detection** — Azure AI Language feature identifying Personally Identifiable Information (names, emails, phones, SSNs, etc.) and returning redacted text.

**Precision** — In classification/detection: percentage of predicted positives that are correct. High precision = few false positives.

**Presence Penalty** — Azure OpenAI parameter (-2 to 2). Positive value penalizes tokens that have appeared at all in the response, encouraging new topics.

**Prompt Flow** — Azure AI Foundry visual workflow builder for generative AI pipelines. Nodes: LLM, Python, embedding, search, etc.

**Prompt Shield** — Azure AI Content Safety feature that detects jailbreak attempts and indirect prompt injection attacks in user inputs.

**Protected Material Detection** — Content Safety feature that prevents models from reproducing copyrighted content (songs, books, code).

**PTU (Provisioned Throughput Unit)** — Azure OpenAI deployment type offering reserved compute capacity with predictable, consistent latency. Use when SLA on response time is required.

---

## R

**RAG (Retrieval-Augmented Generation)** — Architecture pattern: retrieve relevant documents from a knowledge base, inject as context into an LLM prompt, generate grounded response. Reduces hallucination.

**Recall** — In classification/detection: percentage of actual positives that are detected. High recall = few false negatives (few missed detections).

**Reflection** — Agentic pattern where an agent critiques its own output and iteratively improves it before returning the final response.

**Responsible AI** — Microsoft's 6-principle framework: Fairness, Reliability & Safety, Privacy & Security, Inclusiveness, Transparency, Accountability.

---

## S

**Semantic Kernel** — Microsoft open-source framework for building code-first AI agents and multi-agent systems. Used with the Microsoft Agent Framework.

**Semantic Ranker** — Azure AI Search feature that re-ranks results using language model understanding for more relevant results. Requires Standard S1+ tier.

**Skillset** — Azure AI Search component defining the chain of AI processing steps applied during indexing (built-in skills + custom Web API skills).

**Spatial Analysis** — Azure Vision feature (runs as container) that detects people's presence and movement in video feeds. Anonymous detection only — no identification.

**SSML (Speech Synthesis Markup Language)** — XML-based language for controlling Azure Speech TTS output: voice selection, pauses, emphasis, pronunciation, prosody.

---

## T

**temperature** — Azure OpenAI parameter (0–2). 0 = deterministic/consistent. 2 = very creative/random. For factual answers: 0. For creative writing: 0.7–1.0.

**Thread** — In Foundry Agent Service: a conversation session that stores message history between a user and an agent.

**top_p** — Azure OpenAI nucleus sampling parameter (0–1). Restricts token selection to the top P% probability mass. Alternative to temperature (don't use both simultaneously).

**Tracing** — Azure AI Foundry feature that captures the full execution trace of Prompt Flows, including inputs/outputs of each node, retrieved documents, and model reasoning.

---

## U

**Utterance** — In CLU: an example user input used to train an intent. Each intent needs at least 5 utterances; 15+ recommended for good accuracy.

**User-assigned Managed Identity** — Managed Identity that can be shared across multiple Azure resources. Use when one app needs to access multiple Azure services with the same identity.

---

## V

**Vector Search** — Azure AI Search query type that uses embedding vectors to find documents with semantically similar content, regardless of keyword overlap.

**Vector Store** — In Foundry Agent Service: file storage with automatic vectorization enabling agents to search uploaded documents (RAG for agents).

---

*Last updated: March 2026 | AI-102 Exam objectives as of December 23, 2025*
