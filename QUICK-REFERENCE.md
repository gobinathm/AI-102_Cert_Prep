# AI-102 Quick Reference — Exam Cheat Sheet

> Print this. Review it the night before your exam.
> Exam objectives as of December 23, 2025.

---

## Exam Domains & Weights

| # | Domain | Weight |
|---|--------|--------|
| 1 | Plan and Manage an Azure AI Solution | 20–25% |
| 2 | Implement Generative AI Solutions | 15–20% |
| 3 | Implement an Agentic Solution | 5–10% |
| 4 | Implement Computer Vision Solutions | 10–15% |
| 5 | Implement Natural Language Processing Solutions | 15–20% |
| 6 | Implement Knowledge Mining & Information Extraction | 15–20% |

---

## Service Selection Matrix

| Scenario | Service |
|----------|---------|
| Generate text/code from prompts | Azure OpenAI (GPT-4o) |
| Generate images from text | Azure OpenAI (DALL-E) |
| Ground model in your own documents | RAG: OpenAI + Azure AI Search |
| Build autonomous task-completion agents | Foundry Agent Service |
| Analyze image content, detect objects | Azure Vision in Foundry Tools |
| Extract text from images/documents (OCR) | Azure Vision / Document Intelligence |
| Recognize handwritten text | Azure Vision in Foundry Tools |
| Video analysis and indexing | Azure AI Video Indexer |
| Detect people movement in video | Spatial Analysis (Azure Vision) |
| Custom image classification | Custom Vision |
| Custom object detection | Custom Vision |
| Translate text between languages | Azure Translator in Foundry Tools |
| Translate documents | Azure Translator (document translation) |
| Build a custom translation model | Custom Translator |
| Extract key phrases, entities from text | Azure AI Language |
| Detect sentiment and opinions | Azure AI Language |
| Detect PII in text | Azure AI Language (PII Detection) |
| Detect language of text | Azure AI Language (Language Detection) |
| Convert speech to text | Azure Speech (STT) |
| Convert text to speech | Azure Speech (TTS) |
| Customize TTS voice output | SSML with Azure Speech |
| Train custom speech model | Custom Speech (Azure Speech) |
| Recognize user intent from speech | Azure Speech (Intent Recognition) |
| Translate speech in real-time | Azure Speech Translation |
| Build custom NLU with intents/entities | CLU (Conversational Language Understanding) |
| FAQ bot / knowledge base | Custom Question Answering |
| Index and search large document sets | Azure AI Search |
| Semantic search / vector search | Azure AI Search (semantic ranker, vector) |
| Extract structured data from forms/invoices | Document Intelligence (prebuilt model) |
| Train custom document extraction model | Document Intelligence (custom model) |
| Multi-modal document processing (audio/video) | Content Understanding in Foundry Tools |
| Moderate content for harm/safety | Azure AI Content Safety |
| Block specific harmful content patterns | Content filters + blocklists |
| Prevent prompt injection attacks | Prompt Shields (Content Safety) |
| Run AI service without internet | Container deployment |
| Secure access without API keys | Managed Identity |

---

## Old Name → New Name (Know Both!)

| Old / Deprecated Name | Current Name |
|-----------------------|-------------|
| Azure AI Studio | Microsoft Foundry / Azure AI Foundry |
| Form Recognizer | Azure Document Intelligence |
| LUIS | CLU (Conversational Language Understanding) |
| QnA Maker | Custom Question Answering |
| Azure Cognitive Search | Azure AI Search |
| Azure Cognitive Services | Azure AI Services |
| Computer Vision API v3 | Azure Vision in Foundry Tools |
| Azure Personalizer | Azure AI Personalizer (Decision) |

---

## Authentication Patterns

| Pattern | When to Use |
|---------|-------------|
| API Key | Development/testing only |
| Managed Identity (System-assigned) | Production; single resource |
| Managed Identity (User-assigned) | Production; multiple resources share identity |
| Microsoft Entra ID (AAD) | Enterprise SSO scenarios |

**Exam Rule**: "Secure without storing credentials" = **Managed Identity**

---

## Azure AI Search — Key Concepts

```
Data Source → Indexer → Index ← Queries
                ↓
            Skillset (AI enrichment)
                ↓
         Knowledge Store (projections)
```

| Query Type | Syntax |
|-----------|--------|
| Simple | Default keyword matching |
| Lucene | Full Lucene query syntax (regex, fuzzy, proximity) |
| OData | Filter expressions (`$filter`, `$orderby`) |
| Semantic | Natural language understanding + captions |
| Vector | Embedding-based similarity search |
| Hybrid | Keyword + vector combined |

---

## Document Intelligence — Model Types

| Model | Use Case |
|-------|---------|
| Prebuilt Invoice | Extract invoice fields (vendor, amount, date) |
| Prebuilt Receipt | Retail receipt parsing |
| Prebuilt ID Document | Passport, driver's license |
| Prebuilt Layout | Tables, paragraphs, page structure |
| Prebuilt General Document | Key-value pairs from any document |
| Custom Template | Fixed-layout forms (consistent structure) |
| Custom Neural | Variable-layout documents |
| Composed Model | Multiple custom models combined |

---

## Responsible AI — 6 Principles

1. **Fairness** — Equal treatment across demographic groups
2. **Reliability & Safety** — Consistent, safe behavior; fail gracefully
3. **Privacy & Security** — Data protection, access control
4. **Inclusiveness** — Accessible for all users and languages
5. **Transparency** — Explainable decisions; documented behavior
6. **Accountability** — Human oversight; defined governance

**Content Safety Features**:
- Content filters (violence, hate, self-harm, sexual content — 4 severity levels)
- Blocklists (custom banned terms/patterns)
- Prompt Shields (detect jailbreak / indirect prompt injection)
- Groundedness detection (RAG responses cite sources correctly)

---

## Azure OpenAI — Key Parameters

| Parameter | Effect |
|-----------|--------|
| `temperature` (0–2) | Creativity; 0 = deterministic, 2 = very random |
| `max_tokens` | Max response length |
| `top_p` (0–1) | Nucleus sampling; alternative to temperature |
| `frequency_penalty` | Reduce repetition of frequent tokens |
| `presence_penalty` | Encourage new topics |
| `stop` | Stop token(s) |
| `n` | Number of completions to generate |

**Model Families**:
- GPT-4o / GPT-4o mini — Multimodal (text + vision)
- GPT-4 Turbo — Long context, powerful reasoning
- DALL-E 3 — Image generation
- Whisper — Speech-to-text
- text-embedding-ada-002 — Vector embeddings

---

## RAG Architecture Pattern

```
User Query
    ↓
Generate Embedding (Azure OpenAI)
    ↓
Vector Search (Azure AI Search)
    ↓
Retrieved Document Chunks (context)
    ↓
Augment Prompt with Context
    ↓
Azure OpenAI generates grounded response
    ↓
Return to User
```

---

## Agentic Solutions — Key Concepts

| Concept | Description |
|---------|-------------|
| Agent | AI that autonomously executes multi-step tasks |
| Tools | External functions/APIs the agent can call |
| Orchestration | Coordinating multiple agents or steps |
| Foundry Agent Service | Managed agent hosting in Azure AI Foundry |
| Microsoft Agent Framework | Code-first multi-agent (Semantic Kernel) |
| Reflection | Agent evaluates and improves its own output |

---

## Container Deployment — When & How

**Use containers when**:
- No internet connectivity required (edge, offline)
- Data sovereignty / compliance requirements
- Predictable latency needed

**Key requirements**:
- Docker or Kubernetes runtime
- License acceptance via `Eula=accept` env variable
- Billing endpoint and API key still required

---

## CLU vs. Custom Question Answering

| Feature | CLU | Custom QA |
|---------|-----|-----------|
| Purpose | Intent + entity extraction | Question → Answer lookup |
| Input | User utterances | Questions and answers |
| Output | Intent + entities | Answer with confidence score |
| Multi-turn | Via conversation history | Built-in follow-up prompts |
| Use case | Commands, booking bots | FAQ, knowledge bases |

---

## Exam-Day Reminders

- ⏱️ 100 minutes total — ~1 min/question average
- 📝 Choose Python OR C# at the start (irreversible)
- 📚 Microsoft Learn is accessible — use sparingly
- 🔖 Flag uncertain questions and revisit at the end
- 🎯 Read the scenario carefully — the requirement determines the service
- 🔐 "Secure/no keys" → Managed Identity
- 📦 "No internet/offline" → Container deployment
- 💰 "Minimize cost" → Consumption pricing, serverless options
- ✅ "Responsible AI requirement" → Content Safety + content filters

---

*AI-102 Exam objectives as of December 23, 2025*
*Official study guide: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-102*
