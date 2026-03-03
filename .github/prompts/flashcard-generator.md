# Flashcard Generator Prompt — AI-102 Active Recall

## Usage

Use this prompt to generate flashcard-style Q&A pairs for active recall studying.

---

## Prompt Template

```
Generate [NUMBER] flashcard-style question-and-answer pairs for AI-102 exam preparation.
Topic: [TOPIC]

Format each flashcard as:
Q: [Concise question]
A: [Concise answer — 1-3 sentences max]

Focus on testable facts: service limits, feature names, when to use which service, key parameters.
```

---

## Sample Flashcard Sets

### Set 1: Service Names (New vs Old)

Q: What is the new name for Azure Form Recognizer?  
A: Azure Document Intelligence (in Foundry Tools)

Q: What replaced LUIS (Language Understanding)?  
A: CLU — Conversational Language Understanding, part of Azure AI Language

Q: What replaced QnA Maker?  
A: Custom Question Answering, part of Azure AI Language

Q: What is Microsoft Foundry?  
A: The unified platform for building generative AI solutions, formerly known as Azure AI Studio

Q: What is the current name for Azure Cognitive Search?  
A: Azure AI Search

---

### Set 2: Responsible AI

Q: Name the 6 Microsoft Responsible AI principles.  
A: Fairness, Reliability & Safety, Privacy & Security, Inclusiveness, Transparency, Accountability

Q: What Azure service provides content moderation for AI applications?  
A: Azure AI Content Safety

Q: What is a "prompt shield" in Azure AI?  
A: A Content Safety feature that detects and blocks jailbreak attempts and indirect prompt injection attacks

Q: What are content filters in Azure OpenAI?  
A: Category-based filters (violence, hate, self-harm, sexual content) with 4 severity levels that can block or flag generated content

Q: How do you prevent specific words or phrases from appearing in AI outputs?  
A: Use blocklists in Azure AI Content Safety

---

### Set 3: Authentication

Q: What authentication method should you use in production to avoid storing API keys?  
A: Managed Identity (system-assigned or user-assigned)

Q: What is a user-assigned Managed Identity used for, vs system-assigned?  
A: User-assigned is shared across multiple resources; system-assigned is tied to one resource's lifecycle

Q: Where should you store Azure AI service API keys in production?  
A: Azure Key Vault (though Managed Identity is preferred to avoid keys entirely)

---

### Set 4: Azure AI Search

Q: What are the 4 components of an Azure AI Search solution?  
A: Index, Data Source, Indexer, and Skillset

Q: What is a Knowledge Store in Azure AI Search?  
A: A persistent storage location where AI-enriched content is projected into Azure Storage (files, objects, or tables)

Q: What is the difference between semantic search and vector search?  
A: Semantic search uses language understanding for better ranking; vector search uses embedding-based similarity matching

Q: What type of custom skill uses an Azure Function?  
A: A Web API custom skill called via HTTP from the skillset during indexing

---

### Set 5: Azure OpenAI

Q: What temperature value gives the most deterministic (consistent) responses?  
A: 0 (zero) — the model always picks the highest-probability token

Q: What Azure OpenAI model is used to generate vector embeddings?  
A: text-embedding-ada-002 (or text-embedding-3-small/large)

Q: What is RAG?  
A: Retrieval-Augmented Generation — a pattern where retrieved documents are included as context when prompting a language model to reduce hallucination

Q: What parameter limits the length of a model's response in tokens?  
A: max_tokens

Q: What Azure OpenAI model can generate images from text descriptions?  
A: DALL-E 3

---

### Set 6: Container Deployment

Q: When should you use container deployment for Azure AI services?  
A: When internet connectivity is unavailable (edge/offline scenarios) or when data sovereignty requires on-premises processing

Q: Do containers for Azure AI services require a billing endpoint?  
A: Yes — containers still call Azure for billing even when processing data locally

Q: What environment variable must be set to accept the license when running Azure AI containers?  
A: `Eula=accept`

---

### Set 7: Document Intelligence

Q: What is a composed model in Azure Document Intelligence?  
A: Multiple custom models combined so the service automatically selects the best one based on the document type

Q: What is the difference between a template model and a neural model in Document Intelligence?  
A: Template models work for fixed-layout forms; neural models handle variable layouts and are more flexible

Q: Name 3 prebuilt Document Intelligence models.  
A: Invoice, Receipt, ID Document (also: Layout, General Document, Contract, Business Card, W-2, Health Insurance Card)

---

*Generate more sets using: "Generate 10 flashcards for AI-102 topic: [TOPIC]"*
