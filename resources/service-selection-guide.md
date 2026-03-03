# AI Service Selection Guide
## The Most Common AI-102 Exam Question Type: "Which service should you use?"

---

## Decision Framework

When you see "which service should you use," ask yourself:

1. **What is the INPUT?** (text, image, speech, document, video)
2. **What is the OUTPUT?** (structured data, text, audio, search results)
3. **Is it custom or prebuilt?** (custom = train your own model)
4. **What constraint applies?** (cost, offline, latency, compliance)

---

## Text Input Scenarios

| Scenario | Service | Notes |
|----------|---------|-------|
| Detect sentiment of product reviews | Azure AI Language | Built-in sentiment analysis |
| Extract invoice number and total from text | Azure AI Language (NER) or Document Intelligence | Doc Intelligence if from a PDF/image |
| Detect if text contains personal info (SSN, email) | Azure AI Language (PII Detection) | Provides redacted output |
| Identify the language of a text snippet | Azure AI Language (Language Detection) | Supports 120+ languages |
| Translate text from English to Japanese | Azure Translator in Foundry Tools | Supports 100+ languages |
| Translate a Word document preserving formatting | Azure Translator (Document Translation) | Async batch translation |
| Build a custom translation model for medical jargon | Custom Translator | Train with domain-specific parallel text |
| Understand user commands ("Book a flight to Paris") | CLU (Conversational Language Understanding) | Returns intents + entities |
| Answer questions from a policy FAQ | Custom Question Answering | Knowledge base from Q&A pairs |
| Generate a text summary from a long document | Azure OpenAI (GPT-4) | Or Azure AI Language summarization |
| Generate code from a natural language description | Azure OpenAI (GPT-4) | Code generation use case |
| Detect toxic or harmful text | Azure AI Content Safety | Category-based harm detection |
| Prevent prompt injection attacks | Azure AI Content Safety (Prompt Shields) | Security-critical GenAI apps |

---

## Audio / Speech Input Scenarios

| Scenario | Service | Notes |
|----------|---------|-------|
| Transcribe customer service call recordings | Azure Speech (Speech-to-Text) | Batch or real-time |
| Convert text to spoken audio for accessibility | Azure Speech (Text-to-Speech) | Standard or neural voices |
| Customize TTS voice pronunciation/style | SSML + Azure Speech | XML markup language for speech |
| Train a voice model on your brand's custom voice | Custom Neural Voice (Azure Speech) | |
| Identify what a user wants to do from speech | Azure Speech (Intent Recognition) | Integrates with CLU |
| Translate spoken English to French audio | Azure Speech (Speech Translation) | Speech-to-speech |
| Recognize a specific keyword to wake a device | Azure Speech (Keyword Recognition) | Edge/IoT scenarios |

---

## Image Input Scenarios

| Scenario | Service | Notes |
|----------|---------|-------|
| Describe what's in an image (captioning) | Azure Vision in Foundry Tools | Image Analysis feature |
| Detect and locate objects in images | Azure Vision in Foundry Tools | Object detection |
| Extract printed text from a photo | Azure Vision (OCR) | ReadText API |
| Extract handwritten text from notes | Azure Vision (OCR) | Same API, handles both |
| Classify product images into categories | Azure AI Custom Vision | Train custom classifier |
| Detect defects in factory images | Azure AI Custom Vision | Custom object detection |
| Recognize faces and their attributes | Azure AI Face API | Requires access approval |
| Analyze spatial layout of a room in images | Azure Vision in Foundry Tools | Dense captions + tags |

---

## Document Input Scenarios

| Scenario | Service | Notes |
|----------|---------|-------|
| Extract fields from any invoice (vendor, total, date) | Document Intelligence (Prebuilt Invoice) | No training needed |
| Extract data from retail receipts | Document Intelligence (Prebuilt Receipt) | |
| Extract data from passports or driver's licenses | Document Intelligence (Prebuilt ID Document) | |
| Extract text + layout from any PDF | Document Intelligence (Layout model) | Preserves tables, columns |
| Extract custom fields from company-specific forms | Document Intelligence (Custom Template Model) | Fixed layout |
| Extract fields from variable-layout documents | Document Intelligence (Custom Neural Model) | Flexible layout |
| Combine multiple document models for mixed inputs | Document Intelligence (Composed Model) | Routes to best sub-model |
| Search across 100,000 documents by content | Azure AI Search | Full-text + AI enrichment |
| Find documents semantically similar to a query | Azure AI Search (semantic/vector) | Embeddings-based |
| Ingest and process audio recordings as documents | Content Understanding in Foundry Tools | Multi-modal |

---

## Video Input Scenarios

| Scenario | Service | Notes |
|----------|---------|-------|
| Extract transcript and topics from a recorded video | Azure AI Video Indexer | Comprehensive video insights |
| Detect faces appearing in a video | Azure AI Video Indexer | Face detection + recognition |
| Count people entering a retail store | Azure Vision Spatial Analysis | Presence + movement analytics |
| Detect social distancing violations in a video feed | Azure Vision Spatial Analysis | Real-time people tracking |

---

## Knowledge Mining Scenarios

| Scenario | Service | Notes |
|----------|---------|-------|
| Make a SharePoint library searchable with AI extraction | Azure AI Search + skillset | Cognitive enrichment pipeline |
| Extract entities and key phrases during indexing | Azure AI Search (built-in AI skills) | No-code enrichment |
| Call a custom Azure Function during indexing | Azure AI Search (custom skill) | For specialized processing |
| Store enriched content for downstream analysis | Azure AI Search (Knowledge Store) | Projections to Azure Storage |
| Enable users to search with natural language ranking | Azure AI Search (Semantic Ranker) | Requires Standard tier+ |
| Search by similarity to a concept (not just keywords) | Azure AI Search (Vector Search) | Requires embedding field |

---

## Agentic Solution Scenarios

| Scenario | Service | Notes |
|----------|---------|-------|
| Build an AI that autonomously completes multi-step tasks | Microsoft Foundry Agent Service | Managed agent hosting |
| Orchestrate multiple specialized AI agents | Microsoft Agent Framework (Semantic Kernel) | Code-first |
| Build an agent that can call custom tools/APIs | Foundry Agent Service with tool definitions | Define tools as functions |

---

## Responsible AI Scenarios

| Scenario | Service | Notes |
|----------|---------|-------|
| Block specific harmful words from AI outputs | Content Filters + Blocklists (Azure OpenAI) | Custom blocklists |
| Detect violence/hate/sexual content in text | Azure AI Content Safety | 4 categories, 4 severity levels |
| Prevent users from overriding AI system instructions | Prompt Shields | Jailbreak detection |
| Verify AI answers are grounded in provided documents | Groundedness Detection (Content Safety) | RAG quality assurance |
| Detect if AI output contains copyrighted material | Protected Material Detection | Content Safety feature |

---

## Deployment Constraint Scenarios

| Constraint | Architecture | Service |
|------------|-------------|---------|
| No internet access allowed | Container deployment | Most Azure AI services have containers |
| Data must stay on-premises | Container deployment | Same as above |
| Sub-100ms latency needed | Provisioned Throughput (PTU) | Azure OpenAI |
| Variable traffic, pay only for usage | Consumption (pay-per-call) | Most AI services default |
| No API keys in application code | Managed Identity | All Azure AI services |
| Credentials must be rotatable without code changes | Azure Key Vault | Store keys; rotate without redeploy |

---

*This guide covers the most common "which service" patterns tested on AI-102.*
*Study scenario-based decision making — not just what each service does, but WHEN to use it.*
