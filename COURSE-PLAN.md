# AI-102 Exam Preparation — 8-Week Course Plan

> **Goal**: Pass the AI-102 Azure AI Engineer Associate exam
> **Commitment**: ~10–15 hrs/week for newcomers · ~5–8 hrs/week for experienced Azure devs
> **Study Language**: Choose Python or C# and stick with it throughout

---

## Pre-Study Checklist

Before starting, set up your environment:

- [ ] Azure Free Account or Pay-as-you-go subscription
- [ ] Visual Studio Code with Azure extensions
- [ ] Python 3.9+ **or** .NET 8 SDK installed
- [ ] Azure CLI installed and configured (`az login`)
- [ ] Microsoft Foundry access (create an AI Foundry Hub)
- [ ] Bookmarked: [Official Study Guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-102)

---

## Week 1 — Domain 1: Plan and Manage Azure AI Solutions (20–25%)

### Learning Objectives
- Navigate Microsoft Foundry (AI Foundry) portal
- Understand when to use each Azure AI service
- Create and configure Azure AI resources
- Implement Responsible AI principles

### Topics
- [ ] Microsoft Foundry overview: hubs, projects, deployments
- [ ] Azure AI Services portfolio (Vision, Language, Speech, OpenAI, Search, Doc Intelligence)
- [ ] Resource creation: keys, endpoints, regions
- [ ] Authentication: API keys vs. Managed Identity
- [ ] Azure Monitor integration for AI resources
- [ ] Cost management for AI services
- [ ] Responsible AI: content filters, blocklists, prompt shields
- [ ] Azure AI Content Safety service
- [ ] Container deployment for offline scenarios

### Hands-On Lab
📁 `demos/01-plan-manage/`
- Create an Azure AI Services multi-service resource
- Set up Managed Identity authentication
- Enable diagnostic logging and monitor usage
- Configure a Content Safety content filter

### Resources
- [Azure AI Services overview](https://learn.microsoft.com/en-us/azure/ai-services/)
- [Microsoft Foundry documentation](https://learn.microsoft.com/en-us/azure/ai-studio/)
- [Responsible AI principles](https://learn.microsoft.com/en-us/azure/machine-learning/concept-responsible-ai)

---

## Week 2 — Domain 2: Generative AI (Part 1) — Azure OpenAI (15–20%)

### Topics
- [ ] Azure OpenAI models: GPT-4, GPT-4o, DALL-E, Whisper, Embeddings
- [ ] Deployments: standard, provisioned-throughput, global
- [ ] Chat completions API and parameters (temperature, max_tokens, top_p)
- [ ] System prompts and prompt engineering techniques
- [ ] DALL-E image generation
- [ ] Large multimodal models (vision inputs)
- [ ] Azure OpenAI SDK (Python: `openai` library · C#: `Azure.AI.OpenAI`)

### Hands-On Lab
📁 `demos/02-generative-ai/openai/`
- Deploy GPT-4o in Azure AI Foundry
- Call completions API via SDK
- Build a simple chat application
- Generate images with DALL-E

### Resources
- [Azure OpenAI documentation](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Azure OpenAI Python quickstart](https://learn.microsoft.com/en-us/azure/ai-services/openai/quickstart?pivots=programming-language-python)

---

## Week 3 — Domain 2: Generative AI (Part 2) — RAG, Prompt Flow, Fine-tuning

### Topics
- [ ] RAG (Retrieval-Augmented Generation) pattern architecture
- [ ] Grounding models in your data with Azure AI Search
- [ ] Prompt Flow: flows, connections, evaluation
- [ ] Model evaluation metrics (groundedness, coherence, fluency)
- [ ] Fine-tuning a model in Azure OpenAI
- [ ] Parameter tuning for generative behavior
- [ ] Model monitoring: performance and resource consumption
- [ ] Orchestrating multiple generative AI models

### Hands-On Lab
📁 `demos/02-generative-ai/rag/`
- Index custom documents in Azure AI Search
- Connect Azure OpenAI to AI Search for RAG
- Build and run a Prompt Flow
- Evaluate a flow with built-in metrics

### Resources
- [RAG pattern with Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/use-your-data-quickstart)
- [Prompt Flow documentation](https://learn.microsoft.com/en-us/azure/ai-studio/how-to/flow-develop)

---

## Week 4 — Domain 3: Agentic Solutions (5–10%) + Domain 4: Computer Vision (10–15%)

### Domain 3 Topics
- [ ] What is an AI agent? Roles and architecture
- [ ] Microsoft Foundry Agent Service: setup and deployment
- [ ] Microsoft Agent Framework (Semantic Kernel)
- [ ] Multi-agent orchestration patterns
- [ ] Autonomous workflow design

### Domain 4 Topics
- [ ] Azure Vision in Foundry Tools: image analysis features
- [ ] Object detection and image tagging
- [ ] OCR: printed and handwritten text extraction
- [ ] Custom Vision: image classification vs. object detection
- [ ] Training, evaluating, publishing, consuming custom models
- [ ] Azure AI Video Indexer: video insights, transcripts, face detection
- [ ] Spatial Analysis: presence and movement detection

### Hands-On Labs
📁 `demos/03-agentic-solutions/` · `demos/04-computer-vision/`
- Create a simple agent with Foundry Agent Service
- Analyze an image using Azure Vision SDK
- Train a custom image classifier
- Extract insights from a video with Video Indexer

### Resources
- [Azure AI Foundry Agent Service](https://learn.microsoft.com/en-us/azure/ai-studio/how-to/agents)
- [Azure AI Vision documentation](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/)
- [Azure AI Video Indexer](https://learn.microsoft.com/en-us/azure/azure-video-indexer/)

---

## Week 5 — Domain 5: Natural Language Processing (Part 1) — Language & Translation (15–20%)

### Topics
- [ ] Azure AI Language service features:
  - Key phrase extraction
  - Named Entity Recognition (NER)
  - Sentiment analysis and opinion mining
  - PII detection and redaction
  - Language detection
- [ ] Azure Translator in Foundry Tools:
  - Text translation
  - Document translation
  - Custom translation models (training, publishing)
- [ ] SDK usage: `azure-ai-textanalytics` (Python) / `Azure.AI.TextAnalytics` (C#)

### Hands-On Lab
📁 `demos/05-nlp/language/`
- Analyze customer reviews for sentiment + key phrases
- Detect and redact PII in text
- Translate documents with Azure Translator

### Resources
- [Azure AI Language documentation](https://learn.microsoft.com/en-us/azure/ai-services/language-service/)
- [Azure Translator documentation](https://learn.microsoft.com/en-us/azure/ai-services/translator/)

---

## Week 6 — Domain 5: NLP (Part 2) — Speech + Custom Language Models

### Topics
- [ ] Azure Speech in Foundry Tools:
  - Speech-to-Text (batch and real-time)
  - Text-to-Speech + SSML customization
  - Custom Speech: training on domain-specific audio
  - Intent recognition and keyword recognition
  - Speech translation (speech-to-speech, speech-to-text)
  - Generative TTS (natural speaking AI)
- [ ] CLU (Conversational Language Understanding):
  - Intents, entities, utterances
  - Training, evaluating, deploying, testing
  - Backup and recovery
- [ ] Custom Question Answering:
  - Creating a QA project
  - Adding Q&A pairs, importing sources
  - Multi-turn conversations and chit-chat
  - Exporting and multi-language solutions

### Hands-On Lab
📁 `demos/05-nlp/speech/` · `demos/05-nlp/clu/`
- Build a speech-to-text transcription app
- Create a CLU model for a hotel booking bot
- Build a question answering knowledge base

### Resources
- [Azure AI Speech documentation](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/)
- [CLU documentation](https://learn.microsoft.com/en-us/azure/ai-services/language-service/conversational-language-understanding/)
- [Custom Question Answering](https://learn.microsoft.com/en-us/azure/ai-services/language-service/question-answering/)

---

## Week 7 — Domain 6: Knowledge Mining & Information Extraction (15–20%)

### Topics
- [ ] Azure AI Search:
  - Provisioning: service, index, skillset, data source, indexer
  - Built-in cognitive skills vs. custom skills (Azure Functions)
  - Querying: simple syntax, Lucene, OData filters, sorting, wildcards
  - Semantic ranker and semantic configuration
  - Vector search and hybrid search
  - Knowledge Store: file, object, table projections
- [ ] Azure Document Intelligence in Foundry Tools:
  - Prebuilt models: invoice, receipt, ID, contract, layout, general document
  - Custom models: template vs. neural
  - Composed models
  - Training and testing custom models
- [ ] Azure Content Understanding in Foundry Tools:
  - OCR pipelines
  - Summarization, classification, attribute detection
  - Entity and table extraction
  - Multi-modal ingestion (images, documents, video, audio)

### Hands-On Lab
📁 `demos/06-knowledge-mining/`
- Index a set of PDFs with built-in AI skills
- Query the index with filters and semantic ranking
- Extract invoice data with Document Intelligence prebuilt model
- Train a custom document model

### Resources
- [Azure AI Search documentation](https://learn.microsoft.com/en-us/azure/search/)
- [Azure Document Intelligence documentation](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/)
- [Azure Content Understanding](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/)

---

## Week 8 — Review, Practice Exams, and Exam Day Prep

### Week 8 Schedule

| Day | Activity |
|-----|----------|
| Day 1 | Retake practice assessment, note weak areas |
| Day 2 | Deep review: Domains 1 + 2 (highest weight) |
| Day 3 | Deep review: Domains 5 + 6 |
| Day 4 | Deep review: Domains 3 + 4 |
| Day 5 | Full timed mock exam (100 min) |
| Day 6 | Review QUICK-REFERENCE.md; review wrong answers |
| Day 7 | Light review only — rest before exam |

### Exam Day Tips
- ✅ Choose Python OR C# at the start — you cannot switch
- ✅ Microsoft Learn is accessible during the exam — have key doc pages bookmarked
- ✅ Budget ~1 minute per question; flag hard ones and return
- ✅ Scenario-based questions — identify the **requirement** before choosing a service
- ✅ "Minimize cost" → look for consumption-based, serverless, or Standard tier options
- ✅ "No internet access" → always points to container deployment
- ✅ "Secure, no keys exposed" → always points to Managed Identity

### Official Practice Assessment
🔗 [Take the free practice assessment](https://learn.microsoft.com/en-us/credentials/certifications/exams/ai-102/practice/assessment)

---

## Retake Policy

| Attempt | Wait Time |
|---------|-----------|
| 1st retake | 24 hours |
| 2nd retake | 14 days |
| 3rd retake | 14 days |
| 4th retake | 14 days |
| Max retakes per year | 5 |

---

*Good luck! The AI-102 is challenging but very achievable with hands-on practice. Build things — don't just read about them.*
