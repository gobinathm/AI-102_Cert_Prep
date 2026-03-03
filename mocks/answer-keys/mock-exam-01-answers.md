# Mock Exam 1 — Answer Key & Explanations

> Score: Count your correct answers × 20 = your score (max 1000, passing = 700)

---

## Domain 1: Plan and Manage

| Q | Answer | Domain Objective |
|---|--------|-----------------|
| 1 | B | Manage authentication |
| 2 | B | Container deployment |
| 3 | B | Responsible AI |
| 4 | B | Monitor Azure AI resources |
| 5 | B | CI/CD deployment |
| 6 | C | Responsible AI — prompt shields |
| 7 | B | Manage costs |
| 8 | C | Manage authentication |
| 9 | B | Content moderation |
| 10 | B | Container deployment |
| 11 | B | Manage and protect account keys |
| 12 | C | Responsible AI governance |

---

## Domain 2: Generative AI

| Q | Answer | Domain Objective |
|---|--------|-----------------|
| 13 | B | RAG pattern |
| 14 | B | Configure generative parameters |
| 15 | C | Model evaluation |
| 16 | C | Deployment types |
| 17 | B | Context window / token limits |
| 18 | B | DALL-E model constraints |
| 19 | D | Prompt Flow |
| 20 | B | Prompt engineering |
| 21 | B | RAG vs fine-tuning |

---

## Domain 3: Agentic Solutions

| Q | Answer | Domain Objective |
|---|--------|-----------------|
| 22 | C | Agent use cases |
| 23 | B | Multi-agent orchestration |
| 24 | B | Optimize agents |
| 25 | B | HITL / autonomous workflows |

---

## Domain 4: Computer Vision

| Q | Answer | Domain Objective |
|---|--------|-----------------|
| 26 | B | Image analysis features |
| 27 | C | Custom Vision — object detection |
| 28 | B | OCR — printed and handwritten |
| 29 | C | Spatial Analysis — container |
| 30 | B | Video Indexer |
| 31 | A | Evaluate custom vision metrics |

---

## Domain 5: NLP

| Q | Answer | Domain Objective |
|---|--------|-----------------|
| 32 | C | CLU entity types |
| 33 | B | Language Detection |
| 34 | A | Document translation + Custom Translator |
| 35 | C | PII detection |
| 36 | B | Custom Speech |
| 37 | B | Custom Question Answering |
| 38 | A | CLU entity optimization |
| 39 | B | SSML |
| 40 | B | CLU model improvement |

---

## Domain 6: Knowledge Mining

| Q | Answer | Domain Objective |
|---|--------|-----------------|
| 41 | B | AI Search pipeline components |
| 42 | B | Semantic search tier requirements |
| 43 | B | Custom skills |
| 44 | C | Knowledge Store projections |
| 45 | C | Document Intelligence model types |
| 46 | C | Query types — hybrid + semantic |
| 47 | B | Composed models |
| 48 | B | OCR skill for image text |
| 49 | C | Vector search |
| 50 | C | Content Understanding |

---

## Detailed Explanations

### Question 1 — Answer: B
Storing API keys in source code is dangerous because code is committed to version control (GitHub, Azure DevOps), where it can be viewed by anyone with repo access, and appears in build logs. The correct solution is system-assigned Managed Identity — the App Service automatically gets a token from Azure Entra ID without any stored credentials. Option A (rotation) reduces exposure time but doesn't eliminate the root risk. Options C and D don't address the key exposure issue.

### Question 2 — Answer: B
Azure AI containers require three things: `Eula=accept` environment variable (mandatory — container won't start without it), a billing endpoint URL, and an API key for billing registration. The container processes data locally but "phones home" to Azure for billing every 15 minutes. No VPN or internet connection is needed for inference — only for billing.

### Question 3 — Answer: B
Geographic disparity in loan denials = fairness violation. The model has learned historical biases present in the training data. First step is bias analysis to quantify the disparity, then retraining with de-biased, balanced data. Transparency (A) is important but doesn't fix bias. HITL (D) is valuable but doesn't address the root cause in the model.

### Question 4 — Answer: B
Azure Monitor is the correct service for monitoring Azure AI resources. You enable diagnostic settings on the AI resource to route metrics and logs to Log Analytics. Then create metric alert rules with action groups (email/SMS) that trigger when conditions are met (e.g., error rate > 5% for 5 minutes). Azure Advisor gives recommendations, Security Center handles threats, Cost Management handles spend.

### Question 5 — Answer: B
Bicep/ARM templates in a CI/CD pipeline is the correct answer for repeatable, auditable, multi-region deployments. Templates are version-controlled, consistent, and can be deployed to any region by parameterizing the location. Manual portal deployment (A) is error-prone and not auditable at scale. Azure CLI (C) works but is not easily auditable without additional logging. Azure Resource Explorer (D) is read-only for exploring, not cloning.

### Question 6 — Answer: C
"Ignore all previous instructions" = jailbreak attempt = **Prompt Shields** specifically detects and blocks these attacks. Content filters (A) screen content by category (violence, hate, etc.) but don't detect instruction overrides. Blocklists (B) match exact phrases — unreliable since jailbreaks are endlessly varied. Groundedness detection (D) verifies RAG response quality, not input safety.

### Question 7 — Answer: B
Azure AI Language Standard (S) tier uses pay-per-call pricing based on characters processed. There is no "F1", "Premium," or "Enterprise" tier in the options — these are distractors. The Free tier (F0) is limited to 5,000 characters/month (as stated in the question).

### Question 8 — Answer: C
Three services, one app = **user-assigned Managed Identity**. It can be shared across multiple resources and isn't tied to one resource's lifecycle. System-assigned (B) is tied to one resource — if you need to access 3 services from one app, user-assigned is cleaner and better for multi-service scenarios. Key Vault (A) is acceptable but adds a dependency. Service principal (D) requires secret management.

### Question 9 — Answer: B
Content filters in Azure OpenAI are the designated feature for screening generated content by harm category. They evaluate both inputs and outputs. Prompt Shields (C) protect against jailbreak in inputs, not outputs. Fine-tuning (A) can improve safety but doesn't guarantee screening. Python keyword scanning (D) is fragile and not comprehensive.

### Question 10 — Answer: B
Key exam fact: Azure AI containers **do** process data locally (no data leaves the on-premises network) BUT they still require periodic connection to Azure for **billing** purposes. This is the critical nuance. They do not stream input data to Azure (C is wrong). ExpressRoute (D) is not required — just the billing endpoint connection.

### Question 11 — Answer: B
Immediately regenerate (rotate) the compromised key. Azure AI services have two keys (Key 1 and Key 2) — regenerate the compromised one, update all apps using it, and optionally update the remaining key as a precaution. Deleting the repo (A) doesn't help — the key is already exposed. IP restrictions (C) are good practice but don't invalidate the exposed key. Azure subscription password (D) is unrelated to AI service keys.

### Question 12 — Answer: C
Human oversight for AI decisions = **Accountability** principle + **HITL (Human-in-the-Loop)**. Accountability means defining who is responsible for AI decisions and ensuring humans can review, override, or approve critical AI outputs. Transparency (A) is about explainability. Fairness (B) is about equal treatment. Privacy (D) is about data protection.

### Question 13 — Answer: B
RAG is the correct answer for: large document corpus + current data + minimize hallucination. Fine-tuning (A) creates a static snapshot and requires expensive GPU retraining. Temperature=0 (C) prevents creative responses but doesn't ground the model in your specific data. Even with 128K context (D), loading 200,000 documents is impossible — context windows are not that large.

### Question 14 — Answer: B
Low temperature → repetitive outputs. Increasing temperature from 0.1 to 0.8 adds creativity and variety. Increasing max_tokens (A) allows longer responses, not more varied ones. Setting frequency_penalty to -1.0 (C) would actually increase repetition (negative value = encourages repeating tokens). Decreasing top_p (D) would reduce variety further.

### Question 15 — Answer: C
"Professional and fluent but wrong citations" = the model generates well-written responses (high fluency + coherence) that are NOT supported by the retrieved context (low groundedness). Groundedness measures whether the response is substantiated by the provided source documents.

### Question 16 — Answer: C
**Provisioned Throughput Units (PTU)** reserve dedicated capacity, enabling predictable low-latency responses. Standard (A) is shared — latency varies with Azure load. Global Standard (B) routes to best region but doesn't guarantee response times. Serverless (D) is pay-per-call with variable latency.

### Question 17 — Answer: B
Models have a maximum context window (e.g., GPT-4o = 128K tokens). As conversation history grows, older messages get truncated or the model runs out of context. When the system prompt falls out of the context window due to long conversation history, the model loses the behavioral instructions. Fix: implement context window management (summarize older turns, keep only recent messages).

### Question 18 — Answer: B
**DALL-E 3 only supports n=1** (one image per request). This is a frequently tested exam gotcha. DALL-E 2 supports n > 1. Options A, C, D don't address the n parameter limitation.

### Question 19 — Answer: D
Correct RAG Prompt Flow structure: Embedding node (vectorize the query) → Search node (find relevant docs) → LLM node (generate grounded response) → Evaluation flow (score groundedness). The key steps are embedding generation BEFORE search for vector search to work.

### Question 20 — Answer: B
Few-shot prompting with exact format examples is the most reliable way to enforce consistent output structure. Including 3+ examples of the exact JSON schema trains the model's in-context pattern matching. Zero-shot (A) is inconsistent. Chain-of-thought (C) adds reasoning steps, not format enforcement. More tokens (D) doesn't affect format.

### Question 21 — Answer: B
Daily-updated data + accurate recommendations = RAG. Fine-tuning (A, D) requires expensive retraining cycles and doesn't incorporate daily changes. Including the full catalogue in a system prompt (C) would likely exceed token limits and be expensive to run on every request.

### Question 22 — Answer: C
Autonomous, multi-step, no human trigger, monitors + decides + acts = **AI Agent**. This is the textbook definition of an agentic solution. Data Factory (A) is for data pipelines. Chatbots (B) are reactive, not autonomous. Logic Apps (D) can be scheduled but aren't AI agents.

### Question 23 — Answer: B
Complex multi-agent orchestration with dynamic routing and retry logic = **Microsoft Agent Framework (Semantic Kernel)**. Foundry Agent Service (A) is simpler, better for single-agent scenarios. Logic Apps (C) and Durable Functions (D) are general workflow tools — they don't have native AI agent reasoning built in.

### Question 24 — Answer: B
Agent loops = unclear termination conditions. The fix is: (1) clearer instructions with explicit completion criteria, and (2) a maximum iteration limit to prevent infinite loops. Too many tools can cause confusion, but the root cause is missing termination logic, not model size.

### Question 25 — Answer: B
Compliance officer must manually approve = **Human-in-the-Loop (HITL)**. This is a mandatory pause point where the agent waits for human input before proceeding. It's a core pattern for high-stakes agentic workflows.

### Question 26 — Answer: B
Caption (description) + Tags (category labels) = Azure Vision in Foundry Tools. Custom Vision (A) requires training data — unnecessary for general image description. Document Intelligence (C) handles structured documents. Video Indexer (D) is for video, not product images.

### Question 27 — Answer: C
"Detect location of" + "3 different types" + "anywhere on surface" + "custom-trained" = **Custom Vision Object Detection**. Object detection provides bounding boxes. Classification (B) labels the whole image, not defect locations. Azure Vision Objects (A) uses prebuilt models — can't train on custom defect types.

### Question 28 — Answer: B
Azure Vision's **OCR (Read API)** handles both printed and handwritten text in the same API call, across 50+ languages. Caption (A) generates image descriptions. Custom Vision (C) is for classification/detection. Spatial Analysis (D) is for people tracking.

### Question 29 — Answer: C
Count people in real-time + local processing + no cloud video = **Azure Vision Spatial Analysis in a container**. Video Indexer (A) is cloud-based. Face API (B) identifies people — the question says "count" not "identify." Custom Vision (D) needs frame-by-frame image processing, not real-time streaming.

### Question 30 — Answer: B
Transcripts + speaker identification + topics + brand mentions = all Video Indexer capabilities. Azure Speech (A) handles transcription but not all the other insights. Azure Vision (C) is for images, not video. Azure AI Language (D) handles text analysis but doesn't process video.

### Question 31 — Answer: A
- High Precision (0.92) = when the model says "defect," it's usually right (few false positives)
- Low Recall (0.61) = the model misses 39% of actual defects (many false negatives)
- Fix: add more training examples of the missed defect types to improve recall. Option B describes the opposite situation (low precision = too many false positives).

### Question 32 — Answer: C
Account number with consistent format "ACC-XXXXXXX" = **Regex entity**. It matches a predictable pattern. ML entities learn from context but may be inconsistent with strict formats. Prebuilt entities cover standard types (Date, Number, Email) not custom patterns. List entities require exact matches, not patterns.

### Question 33 — Answer: B
Detecting the language of incoming text = **Azure AI Language — Language Detection** feature. Azure Translator (A) translates text (detects language as a side effect). CLU (C) is for intent extraction. Azure Speech (D) identifies spoken language, not written text.

### Question 34 — Answer: A
Two steps needed: (1) **Document Translation API** for PDFs preserving formatting + (2) **Custom Translator** trained on pharmaceutical parallel corpora for domain-specific accuracy. Azure AI Language (B) doesn't do document translation. Custom Speech (C) is unrelated. Google Translate (D) is not Azure — never use competitor services in Azure exam answers.

### Question 35 — Answer: C
Remove personal data (names, DOB, SSN) before AI training = **PII Detection with text redaction**. Azure AI Language returns both the identified PII entities AND the redacted version of the text. NER (A) identifies entities but doesn't redact. Key phrases (B) and sentiment (D) are unrelated to PII.

### Question 36 — Answer: B
Domain-specific vocabulary, non-standard pronunciations, poor recognition accuracy = **Custom Speech**. You train it with recordings + transcripts of the specific terminology. Switching to batch (A) doesn't help accuracy. Confidence threshold (C) filters results but doesn't improve recognition. Azure AI Language (D) processes text, not audio.

### Question 37 — Answer: B
"Answer questions from policy documents" + "exact answers" + "no intent classification" = **Custom Question Answering**. CLU (A) is for intent + entity extraction from commands. OpenAI fine-tuning (C) is overkill — expensive and static. Text summarization (D) summarizes, doesn't answer specific questions.

### Question 38 — Answer: A
"JFK" is an airport code — a specific, enumerable list of values. **List entity** with all airport codes (JFK, LAX, ORD, etc.) would reliably match these. ML entities might miss airport codes they haven't seen in training. Prebuilt entities don't have airport codes. Increasing utterances (C) helps the ML entity but List is more reliable for fixed sets.

### Question 39 — Answer: B
Pauses, emphasis, currency pronunciation = **SSML (Speech Synthesis Markup Language)**. SSML's `<break>`, `<emphasis>`, and `<say-as interpret-as="currency">` tags handle all three requirements. Standard TTS (A) doesn't support per-utterance control. Custom Neural Voice (C) trains a brand voice but doesn't add pauses/emphasis. AI Language (D) processes text meaning, not speech synthesis control.

### Question 40 — Answer: B
"Users phrase things differently" = model hasn't seen enough variety. **Add diverse utterances from production logs** — real user input patterns. Lower confidence threshold (A) would increase recall but also false positives. Entity linking (C) is for NER disambiguation. Regional deployment (D) doesn't affect model quality.

### Question 41 — Answer: B
PDF extraction + entity recognition + searchable content = full AI Search pipeline: **Index** (schema) + **Data Source** (Blob connection) + **Indexer** (crawls Blob) + **Skillset** (Document Extraction + NER built-in skills). No custom code needed since these are all built-in skills. An indexer without skillset (A) would index raw PDFs without AI enrichment.

### Question 42 — Answer: B
**Semantic search requires Standard S1 tier or higher**. It is NOT available on Free (F) or Basic tiers. This is a frequently tested exam gotcha. It doesn't require a minimum document count (50K is not a real requirement). Vector fields are required for vector search, not semantic search.

### Question 43 — Answer: B
Custom ML model via REST API = **custom Web API skill**. The skillset calls your REST endpoint with document data and receives custom classification output. Built-in skills (A, C) are Azure-provided — you can't point them to your own model. Azure Function (D) would need to be wrapped as a Web API skill to be used in a skillset.

### Question 44 — Answer: C
Power BI access + enriched content in structured rows/columns = **Table projection** to Azure Table Storage. Table projections create rows that can be queried by BI tools. File projections (A) store binary files. Object projections (B) store JSON blobs. "Index projection" (D) is not a valid knowledge store projection type.

### Question 45 — Answer: C
300 different layouts, variable structure = **Custom Neural model**. Neural models are designed for documents where structure varies across instances. Template models (B) require consistent fixed layouts. Prebuilt Invoice (A) works for standard invoices but may miss company-specific fields. A composed model of 300 sub-models (D) would require training 300 separate models — impractical.

### Question 46 — Answer: C
"Natural language query" + "true relevance" + "not just keyword frequency" = **Hybrid search with semantic ranking**. Hybrid combines keyword recall with vector (semantic) similarity, and semantic ranking re-ranks results using language understanding. Simple (A) and Lucene (B) are keyword-based. OData filters (D) pre-filter — they don't rank by relevance.

### Question 47 — Answer: B
Single API call, automatic routing between receipt and invoice models = **Composed model**. A composed model internally routes each document to the best-matching sub-model based on document type confidence. Running both and picking the winner (A) requires two API calls. Layout model (C) extracts structure but not semantic field meanings. Manual classifier (D) adds complexity and a separate pipeline step.

### Question 48 — Answer: B
"Image content (diagrams with labels) not searchable" = OCR hasn't been run on images. Add **OCR skill** to extract text from images + **Text Merge skill** to combine extracted text with the main document text field. Document Extraction (A) extracts document text but not image content within PDFs. Image Analysis (C) generates tags/captions, not full text. Language Detection (D) is unrelated.

### Question 49 — Answer: C
"Conceptually similar" + 2 million documents = **Vector search** with embedding fields. Vector search uses mathematical similarity between embeddings — it finds documents with similar meaning even with different words. Semantic search (B) re-ranks keyword results by relevance but doesn't find conceptually similar documents without keyword overlap. Lucene proximity (A) is keyword-based. OData filters (D) match exact values.

### Question 50 — Answer: C
Documents + images + audio + video in one unified pipeline = **Azure Content Understanding in Foundry Tools**. It's specifically designed for multi-modal ingestion. Azure AI Search (A) can combine skillsets but isn't natively multi-modal for audio/video. Document Intelligence (B) handles documents and forms only. Azure OpenAI GPT-4o vision (D) processes images in prompts but isn't an extraction pipeline.

---

*Mock Exam 1 complete. Try Mock Exam 2 after reviewing your weak areas.*
