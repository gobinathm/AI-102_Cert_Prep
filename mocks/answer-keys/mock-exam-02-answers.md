# Mock Exam 2 — Answer Key & Explanations

> Score: Count your correct answers × 20 = your score (max 1000, passing = 700)

---

## Quick Answer Reference

### Domain 1: Plan and Manage
| Q | Answer |
|---|--------|
| 1 | B |
| 2 | B |
| 3 | B |
| 4 | C |
| 5 | C |
| 6 | C |
| 7 | B |
| 8 | B |
| 9 | B |
| 10 | B |
| 11 | C |
| 12 | B |

### Domain 2: Generative AI
| Q | Answer |
|---|--------|
| 13 | B |
| 14 | B |
| 15 | C |
| 16 | B |
| 17 | B |
| 18 | B |
| 19 | B |
| 20 | C |
| 21 | B |

### Domain 3: Agentic Solutions
| Q | Answer |
|---|--------|
| 22 | B |
| 23 | C |
| 24 | C |
| 25 | C |

### Domain 4: Computer Vision
| Q | Answer |
|---|--------|
| 26 | B |
| 27 | B |
| 28 | B |
| 29 | B |
| 30 | B |
| 31 | B |

### Domain 5: NLP
| Q | Answer |
|---|--------|
| 32 | B |
| 33 | B |
| 34 | B |
| 35 | A |
| 36 | B |
| 37 | B |
| 38 | B |
| 39 | A |
| 40 | C |

### Domain 6: Knowledge Mining
| Q | Answer |
|---|--------|
| 41 | B |
| 42 | B |
| 43 | C |
| 44 | D |
| 45 | C |
| 46 | B |
| 47 | B |
| 48 | C |
| 49 | C |
| 50 | B |

---

## Detailed Explanations

### Question 1 — Answer: B
**Azure OpenAI cost control** requires two layers: (1) **Token-per-minute (TPM) rate limits** on deployments prevent runaway usage by capping how many tokens can be consumed, and (2) **Azure Cost Management budget alerts** notify you before spending exceeds thresholds. Restricting portal access (A) is impractical. Deleting/recreating (C) is disruptive. Content filters (D) screen for safety, not cost.

### Question 2 — Answer: B
**Separate resources + user-assigned Managed Identity + Azure Monitor** satisfies: independence (separate resources), no credentials in code (Managed Identity), and central audit capability (Monitor logs). Shared API key (A) provides no isolation or audit trail. Service principals with Key Vault (C) still require secret management. API Management (D) adds a layer but doesn't eliminate credentials if teams access AI directly.

### Question 3 — Answer: B
Gendered language favoring certain groups = **Fairness** violation. The AI team is accountable (Accountability principle) — they built and deployed the system. The fix is bias assessment and remediation. Transparency (A, C) and Inclusiveness (D) are important but the primary violation here is fairness in output generation.

### Question 4 — Answer: C
Azure AI containers require a periodic connection to the **billing endpoint** for usage reporting. If the firewall blocks outbound connections to Azure billing, the container will eventually stop functioning. It doesn't need internet for inference (A is wrong). Deleting the Azure resource (B) would also cause this, but the question says "six months after deployment" suggests the setup was working, then something changed — firewall policy changes are more likely than resource deletion.

### Question 5 — Answer: C
Hosting a Foundry hub in West Europe means that **data processed in that project stays within the West Europe region**. This is the data residency guarantee — not that models must be from that region (A, B), and it doesn't restrict connected services (D).

### Question 6 — Answer: C
Reproducing copyrighted lyrics from a prompt = **Protected Material Detection**. This Content Safety feature specifically identifies and blocks reproduction of copyrighted content (songs, books, code). Content filters (A) screen for harm categories. Prompt Shields (B) detect jailbreak attempts. Groundedness (D) verifies RAG factuality.

### Question 7 — Answer: B
HR AI governance requirements (human oversight + audit trail + governance) = **HITL + audit logging + governance framework**. This is the Accountability principle in action. Fine-tuning (A) improves accuracy but doesn't add oversight. Managed Identity (C) handles authentication. Content filters (D) handle content safety.

### Question 8 — Answer: B
High latency during business hours = classic pattern of hitting **transactions-per-second (TPS) throttling**. Azure AI services have rate limits per tier. The fix is to either upgrade to a higher tier (more TPS) or distribute load across multiple regional deployments. HTTPS (A) is always on by default. Managed Identity (C) doesn't significantly affect latency. Compressing inputs (D) might help slightly but doesn't address rate limiting.

### Question 9 — Answer: B
CI/CD pipelines authenticating to Azure without stored credentials = **workload identity federation**. GitHub Actions and Azure DevOps both support this — the pipeline gets a short-lived OIDC token from the CI provider, which Azure trusts without any secrets. Storing client secret in pipeline vars (A) is a credential that can be leaked. Hardcoding credentials (C) is the worst option. API key (D) is still a stored credential.

### Question 10 — Answer: B
Both Azure AI Vision and Azure AI Language containers require: `Eula=accept` + a billing endpoint connection. The billing endpoint connection requires internet access — this is the shared constraint for both services in an air-gapped environment. You would need to make periodic firewall exceptions for billing, or use Azure Stack for full air-gap support.

### Question 11 — Answer: C
Azure Policy with a **deny** effect causes deployments that violate the policy to **fail at deployment time** — the resource is never created. This is the purpose of Azure Policy enforcement mode. The policy does not auto-fix (B), doesn't just alert (A), and doesn't apply CMK retroactively (D).

### Question 12 — Answer: B
Model cards document training data, biases, performance metrics, and intended use = **Transparency** (explain how the model works), **Fairness** (document demographic performance), and **Accountability** (define intended use and limits). This satisfies multiple principles simultaneously, making B the most complete answer.

### Question 13 — Answer: B
**Fine-tuning creates a static knowledge snapshot at training time**. When documentation changes, the model's knowledge doesn't. RAG solves this by dynamically retrieving current documents at inference time — the index is updated separately from the model. This is the fundamental fine-tuning limitation for dynamic knowledge scenarios.

### Question 14 — Answer: B
Requirements: creative variety + no feature repetition + 200 word limit →
- `temperature=0.9`: creative and varied responses
- `max_tokens=200`: enforces word limit
- `frequency_penalty=0.8`: actively penalizes repeating tokens/phrases already in the response
Option A (temperature=0) gives deterministic, repetitive output. Option C (temperature=2.0) is extremely random, often producing incoherent text. Option D (top_p=0.1) is very restrictive and would reduce variety.

### Question 15 — Answer: C
"Relevant and grounded" (high relevance + groundedness) but "doesn't feel natural to read" = low **coherence/fluency**. Fluency measures grammatical correctness and natural language quality. Coherence measures logical structure. If testers say it reads unnaturally, it's a writing quality issue.

### Question 16 — Answer: B
System prompt instructions being ignored in long conversations = **context window truncation**. When conversation history grows long, earlier tokens (including the system prompt) get dropped. Fix: implement context management (summarize or trim history), or reinforce key instructions at the end of each user message.

### Question 17 — Answer: B
"Track retrieved documents, chunks, intermediate reasoning" = **Tracing in Azure AI Foundry**. Tracing captures the full execution graph of a Prompt Flow, including each node's inputs and outputs, including which documents were retrieved, what chunks were selected, and the model's reasoning steps. Azure Monitor (A) tracks infrastructure metrics. Application Insights (D) tracks application telemetry but not AI-specific flow details.

### Question 18 — Answer: B
Landscape banner image + HD quality: `quality="hd"`, `size="1792x1024"` (width > height = landscape), `n=1` (DALL-E 3 requirement). Option C uses portrait orientation (1024x1792). Option D uses `n=3` which DALL-E 3 doesn't support.

### Question 19 — Answer: B
**Fine-tuning captures knowledge at training time and doesn't update dynamically**. A 6-hour update cycle would make the fine-tuned model outdated within hours of each training run, and retraining every 6 hours is prohibitively expensive. RAG with Azure AI Search, where the index is refreshed every 6 hours, is the correct solution.

### Question 20 — Answer: C
One LLM validates another's output and prompts a retry if poor = **Reflection**. In the reflection pattern, the agent critiques its own (or a peer LLM's) output against quality criteria, then triggers regeneration if quality is insufficient. RAG (A) is about document retrieval. Prompt chaining (B) is static sequential steps. Multi-agent orchestration (D) involves delegation to specialized agents, not self-critique.

### Question 21 — Answer: B
Processing images + text together = **GPT-4o with multimodal messages**. GPT-4o accepts `image_url` type content blocks alongside text. GPT-4 Turbo (A) may or may not be vision-capable depending on version. DALL-E (C) generates images, it doesn't analyze them. Option D (Vision + GPT-4 in two steps) works but is less accurate than native multimodal, since GPT-4o reasons over the image directly.

### Question 22 — Answer: B
"Check against policy rules API" = the most critical capability is **function calling** to invoke the external policy rules API. File search searches uploaded files. Code interpreter runs Python code. Azure AI Search queries a search index. The core of this scenario is integrating with a live rules API.

### Question 23 — Answer: C
Routing failures = insufficient routing logic in orchestrator instructions. **Improve routing criteria and add examples** — tell the orchestrator exactly which agent handles which type of task, with clear examples. Higher temperature (A) would make routing more random, not more accurate. More agents (B) doesn't fix routing confusion. HITL for all routing (D) defeats the purpose of the autonomous system.

### Question 24 — Answer: C
"Execute Python code" + "calculate from Excel" + "generate charts" = **Code interpreter**. This Foundry Agent Service tool runs Python code in a sandboxed environment and can process files. File search (A) only searches text content. Function calling (B) calls external APIs. Azure AI Search (D) queries a search index.

### Question 25 — Answer: C
Agent sending emails too early = **explicit ordering needed in instructions**. Adding "Only send email AFTER all analysis steps are complete and verified" gives the agent clear sequential logic. Reducing iterations (A) might prevent completion. Order of tool definitions (B) doesn't control execution order — the model decides. Higher temperature (D) adds randomness, not order.

### Question 26 — Answer: B
Fixed-layout medical forms with checkboxes = **Custom Template model**. Template models are specifically designed for forms with consistent positions and structure. The prebuilt General Document model (A) extracts key-value pairs from varied documents but may miss checkboxes reliably. Neural model (C) is for variable layouts — unnecessary here. Azure Vision OCR (D) extracts text but doesn't understand form structure.

### Question 27 — Answer: B
Company-specific products + position detection + stocking analysis = **Custom Vision Object Detection** trained on the company's product images. Prebuilt Azure Vision (A) only knows general objects, not brand-specific products. Document Intelligence (C) is for documents. Video Indexer (D) is for video analysis, not shelf images.

### Question 28 — Answer: B
Class_C: Precision=0.45, Recall=0.92
- High Recall: the model detects almost all actual Class_C instances
- Low Precision: when the model predicts Class_C, it's wrong 55% of the time = **high false positive rate**

The model is over-triggering on Class_C — classifying other things as Class_C too often. Fix: add more diverse training examples of the other classes so the model learns clearer boundaries, and review which images are being confused with Class_C.

### Question 29 — Answer: B
Video archive + find public figures on screen = **Azure AI Video Indexer with face identification**. Note: face identification features require additional access approval from Microsoft due to responsible AI controls. Azure Vision People detection (A) only finds people's locations, not identities. Custom Vision (C) would require training on thousands of celebrity images. Face API (D) can identify faces but is designed for images, not video archives at scale.

### Question 30 — Answer: B
Degraded paper + faded handwriting + mixed printed + handwritten = **Azure Vision OCR (Read API)**. It handles both printed and handwritten text in the same call, including degraded inputs. Document Intelligence models (A, C) also use OCR but are focused on structured field extraction. Azure AI Language (D) processes text, not images.

### Question 31 — Answer: B
Lighting conditions changed = **training data doesn't represent production conditions**. The fix is adding training images under the new conditions (night-shift lighting). Adjusting confidence threshold (A) filters results but doesn't improve the model's ability to see in low light. Switching to built-in models (C) doesn't fix lighting — those models also degrade in poor conditions. Deploying a second model (D) could work but maintaining two models adds complexity — better to retrain one robust model.

### Question 32 — Answer: B
50+ languages + no language-specific configuration = **Azure AI Language sentiment analysis with automatic language detection**. The service automatically detects language and applies sentiment analysis. CLU (A) requires language-specific intent definitions. Azure Translator (C) doesn't have sentiment analysis. Custom models (D) require training per language.

### Question 33 — Answer: B
Scanned PDF → foreign language → extract entities: **Document Intelligence (Layout) → Azure Translator → Azure AI Language NER**. First extract text from the scanned PDF (Document Intelligence OCR/Layout), then translate to English (Translator), then extract entities (NER). You need OCR first since the content is scanned, not digital text.

### Question 34 — Answer: B
Low F1 on one intent despite many utterances = **overlap with another intent** (CancelReservation). When intents have similar phrasing ("I want to change my booking" vs "I want to cancel my booking"), the model confuses them. Review utterances across both intents and make distinctions clearer. More utterances alone (A) won't help if they're still ambiguous relative to CancelReservation.

### Question 35 — Answer: A
SSML requirements:
- Female neural voice: `<voice name="en-US-AriaNeural">`
- 1-second pause between sentences: `<break time="1s"/>`
- Digit-by-digit phone numbers: `<say-as interpret-as="telephone"/>`

Example:
```xml
<speak>
  <voice name="en-US-AriaNeural">
    Call us at <say-as interpret-as="telephone">5551234</say-as>.
    <break time="1s"/>
    We're available 24/7.
  </voice>
</speak>
```

### Question 36 — Answer: B
BLEU score 28 vs target 45 = insufficient training data. Custom Translator models typically need **50,000+ parallel sentence pairs** for good results. 5,000 pairs is too few, especially for technical domain content. Region (A) doesn't affect translation quality. Document mode (C) is an API mode, not a training improvement. Reducing data (D) would make it worse.

### Question 37 — Answer: B
Speech input + intent understanding = **CLU connected to Azure Speech Intent Recognition**. Azure Speech has native CLU integration — you can connect a deployed CLU model to the Speech recognizer to get intents directly from audio in one call. Key Phrase Extraction (A) extracts phrases, not intents. Custom QA (C) answers questions, not actions. Translator (D) is unrelated.

### Question 38 — Answer: B
"Tell me more about that" = follow-up reference = **multi-turn conversation**. Multi-turn prompts allow each Q&A pair to have follow-up questions that maintain conversation context. Chit-chat (C) adds personality responses ("Hello!", "How are you?") but doesn't handle topic-specific follow-ups. Entity recognition (A) is for NER, not conversation flow. Multiple regions (D) is about availability, not features.

### Question 39 — Answer: A
Three requirements:
- Abbreviations (YoY → "year over year"): `<say-as interpret-as="spell-out">` spells out letters; but better is `<sub alias="year over year">YoY</sub>` — however the `<say-as interpret-as="spell-out">` option in answer A is the closest to "abbreviation handling" in the options given
- Currency: `<say-as interpret-as="currency">`
- Table cell pauses: `<break/>`

Answer A is correct. Note: in practice, `<sub alias="year over year">YoY</sub>` is more precise for abbreviations, but among the given options, A is the only one that includes the relevant elements for all three requirements.

### Question 40 — Answer: C
Custom Question Answering knowledge bases export as **TSV (tab-separated values)** format. This is a tested exam fact. JSON (A), XML (B), and Parquet (D) are not the export format for Custom QA.

### Question 41 — Answer: B
Natural language queries + most relevant results = **Semantic ranker on Standard S1+**. Semantic ranker uses language understanding to re-rank results by true relevance. Lucene (A) is keyword-based. Vector search (C) works well but generating embeddings for 5M documents has significant cost and storage requirements. OData filters (D) are for filtering, not relevance ranking.

### Question 42 — Answer: B
Documents being skipped with parse errors = **investigate the errors**. Check the indexer execution history for specific error messages. Common causes: corrupted PDFs, password-protected files, or encoding issues. The Document Extraction skill handles complex PDF parsing. Increasing the failure threshold (A) hides the problem. Recreating the indexer (C) won't fix the underlying document issues. Changing to SQL (D) doesn't address PDF parsing.

### Question 43 — Answer: C
SQL-like queries on enriched entity data for BI team = **Table projections to Azure Table Storage**. Table projections create structured rows with columns for each enriched field, enabling query tools to access the data. Object projections (A) are JSON blobs, not queryable rows. File projections (B) store binary files. "Index projections" (D) is not a valid knowledge store projection type.

### Question 44 — Answer: D
Mixed layouts within one document type (expense reports, same purpose but varying formats) = **single Custom Neural model trained on all layouts**. Neural models are designed to handle layout variation within a category. Separate models per layout (C) adds maintenance overhead. Template model (B) requires fixed layouts. Prebuilt Receipt (A) isn't designed for expense reports.

### Question 45 — Answer: C
Custom pattern (CPD-XXXXXX) not covered by built-in skills = **custom Web API skill (Azure Function) with regex**. Built-in NER (B) doesn't support custom patterns via configuration. Key Phrase Extraction (A) extracts natural language phrases, not identifiers. Entity Linking (D) links entities to knowledge bases, not custom patterns.

### Question 46 — Answer: B
**Critical vector search rule**: Embeddings must be generated by the **same model for both indexing and querying**. Different embedding models produce vectors in different semantic spaces — they're not comparable. ada-002 (1536 dims) and embedding-3-large (3072 dims) are in different spaces; similarity scores are meaningless across models. Always use the same embedding model end-to-end.

### Question 47 — Answer: B
Composed models require all component models to be **published**. `model-invoices-v3` is trained but NOT published — it cannot be included until it is published to a deployment slot. Only published models (receipts-v2 and contracts-v1) can be composed.

### Question 48 — Answer: C
Binary image files extracted from PDFs = **File projections**. File projections store the actual image binary files in Azure Blob Storage. Table projections (A) store structured data. Object projections (B) store JSON documents. "Index projection" (D) is not a knowledge store projection type.

### Question 49 — Answer: C
Filter content during indexing = **custom skill that flags/excludes**. A custom Web API skill can evaluate each document's content and either exclude it (return empty output) or mark it for filtering. Index analyzers (A) handle text tokenization, not content filtering. OData query filters (B) filter at query time, not during indexing. Semantic ranker (D) ranks relevance, doesn't filter content.

### Question 50 — Answer: B
Visual search (image → similar products) = **multimodal embeddings (image → vector) + vector search**. Azure OpenAI can generate embeddings from images; these are stored as vector fields in the index. At query time, the uploaded image is converted to an embedding and vector-searched against indexed product embeddings. Azure Vision tagging (A) gives text labels, not visual similarity embeddings. Custom Vision (C) classifies into categories, not similarity search. Video Indexer (D) is for video.

---

*Finished both mock exams? Compare your scores and weak areas.*
*Review domain docs for any consistently missed topic.*
*Good luck on the AI-102 exam!*
