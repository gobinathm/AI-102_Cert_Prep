# AI-102 Full Mock Exam — Set 2
## 50 Questions · 100 Minutes · Passing Score: 700/1000

> **Instructions**
> - Set a 100-minute timer before starting
> - This exam focuses on harder scenario-based and trade-off questions
> - Check answers in `answer-keys/mock-exam-02-answers.md`
> - Score: count correct × 20 points (max 1000)

---

## Domain 1: Plan and Manage (~12 questions)

---

**Question 1**

A data scientist at your company has been running Azure OpenAI experiments. The Azure Cost Management dashboard shows unexpected spend of $15,000 this month — 10x the budget. No usage alerts were configured.

What should you implement to prevent this from happening again?

A) Restrict access to the Azure portal for all users
B) Configure token-per-minute (TPM) rate limits on the Azure OpenAI deployment and set Azure Cost Management budget alerts
C) Delete the Azure OpenAI resource and recreate it each month
D) Enable content filters to reduce the number of API calls

---

**Question 2**

Your organization needs to use Azure AI services across 20 development projects. Each project team should be able to use the services independently, but central security must audit all API calls and enforce that no team stores credentials in code.

What architecture satisfies all requirements?

A) One Azure AI Services resource with a shared API key distributed to all teams
B) Separate Azure AI resources per project; each using user-assigned Managed Identity; audit via Azure Monitor logs
C) One service principal per team, with passwords stored in Azure Key Vault
D) Azure API Management layer in front of all AI services with a subscription key

---

**Question 3**

A company's AI system generates product descriptions. Independent testing shows the system produces descriptions using gendered language that favors certain demographic groups. The AI development team denies there is a problem.

Which Responsible AI principle is being violated, and who is accountable?

A) Reliability — the QA team should have caught this in testing
B) Fairness — the AI team is accountable; the system needs bias assessment and remediation
C) Transparency — publish the model's training methodology publicly
D) Inclusiveness — translate outputs into multiple languages

---

**Question 4**

Your company deploys Azure AI Language containers on-premises for a regulated financial institution that prohibits any data leaving their network. Six months after deployment, the containers stop functioning.

What is the most likely cause?

A) The container images are outdated
B) The Azure AI service resource was deleted from the Azure subscription
C) The billing endpoint connection has been blocked by the network firewall
D) The on-premises Docker daemon needs updating

---

**Question 5**

You are building an Azure AI Foundry project for a healthcare provider. The project hub must be in West Europe due to data residency requirements. What constraint does this create?

A) Only English language models can be deployed
B) All AI models deployed in the project must also be hosted in West Europe
C) Patient data processed in the project stays within West Europe
D) The project cannot connect to Azure AI Search

---

**Question 6**

A company's Azure OpenAI deployment is serving a public chatbot. Security testing reveals the chatbot will reproduce copyrighted song lyrics when asked to "continue the pattern" with the opening lines.

Which Content Safety feature specifically addresses this?

A) Content filters set to maximum severity
B) Prompt Shields with jailbreak detection
C) Protected Material Detection
D) Groundedness detection

---

**Question 7**

Your team is considering using Azure AI services to analyze HR-related documents. The legal team requires that before any AI system makes decisions about employees, there must be documented human oversight and an audit trail.

Which Responsible AI components should you implement?

A) Fine-tune the model on HR policies only
B) Implement Human-in-the-Loop reviews, maintain decision audit logs, and document the AI governance framework
C) Use Managed Identity so no API keys are stored
D) Enable content filters to prevent inappropriate outputs

---

**Question 8**

An Azure AI Language resource in East US is experiencing intermittent high latency (3+ seconds) during business hours. The application requires sub-500ms response times.

What should you investigate first, and what is the likely fix?

A) Enable HTTPS — the API calls are being transmitted unencrypted
B) Check if the resource has hit its transactions-per-second (TPS) limit; scale up the tier or add regional load balancing
C) Enable Managed Identity to reduce authentication overhead
D) Compress the input documents before sending them

---

**Question 9**

Your company's CI/CD pipeline deploys Azure AI resources using Bicep templates. During deployment to production, you need the pipeline to authenticate to Azure without using stored credentials.

What should you configure?

A) Store the service principal client secret in the pipeline's environment variables
B) Use a workload identity federated credential for the CI/CD pipeline (GitHub Actions / Azure DevOps)
C) Hardcode the subscription owner credentials in the Bicep template parameters file
D) Create an API key and store it in the pipeline's secret manager

---

**Question 10**

A manufacturing client needs to deploy Azure AI Vision for quality inspection in a facility with zero internet connectivity due to air-gap security requirements. The client also needs Azure AI Language for report generation.

Which constraint affects BOTH services in this deployment scenario?

A) Both services require internet connectivity for inference
B) Both services require Eula=accept and a billing endpoint — but the billing endpoint call requires internet access
C) Only Azure AI Vision supports container deployment; Language requires cloud
D) Air-gapped containers stop working after 7 days

---

**Question 11**

An organization uses Azure Policy to enforce that all Azure AI Services resources must use customer-managed keys (CMK) for encryption. A developer deploys a new Azure AI Language resource without CMK.

What happens?

A) The resource deploys but generates a security alert in Azure Defender
B) The Azure Policy automatically enables CMK on the resource
C) The deployment fails with a policy violation error
D) The resource deploys and the CMK is automatically applied after 24 hours

---

**Question 12**

Your AI governance committee requires all AI models in production to have documented model cards containing: training data sources, known biases, performance metrics by demographic, and intended use cases.

Which Responsible AI principle does this fulfill?

A) Fairness and Accountability only
B) Transparency, Fairness, and Accountability
C) Privacy and Security only
D) Inclusiveness and Reliability

---

## Domain 2: Generative AI (~9 questions)

---

**Question 13**

A company ran a 6-month fine-tuning project on GPT-4 with their proprietary technical documentation. After deployment, users report the model answers questions incorrectly because the documentation has been updated since fine-tuning.

What is the fundamental architectural mistake, and what should they switch to?

A) The model was over-trained; reduce the number of training epochs
B) Fine-tuning captured a static knowledge snapshot; switch to RAG with Azure AI Search for dynamic knowledge retrieval
C) The fine-tuned model was deployed in the wrong region
D) The prompt temperature is too high after fine-tuning; set it to 0

---

**Question 14**

You are configuring an Azure OpenAI deployment to generate product descriptions. The requirements are:
- Responses must be creative and varied
- Responses must not repeat product features already mentioned
- Maximum 200 words per description

Which parameter combination is most appropriate?

A) temperature=0, max_tokens=200, frequency_penalty=0
B) temperature=0.9, max_tokens=200, frequency_penalty=0.8
C) temperature=2.0, max_tokens=200, presence_penalty=-1.0
D) top_p=0.1, max_tokens=200, frequency_penalty=0

---

**Question 15**

A company evaluates their RAG-based chatbot. Internal testers rate answers as relevant and grounded, but real users report the answers don't feel natural to read. Which evaluation metric is lowest?

A) Groundedness
B) Relevance
C) Coherence / Fluency
D) Similarity

---

**Question 16**

Your Azure OpenAI solution processes medical research queries. The system prompt instructs the model to "Always recommend consulting a doctor." During evaluation, 15% of responses don't include this recommendation despite the system prompt.

What is the most likely cause?

A) The content filter is removing the recommendation
B) Long conversation context is truncating the system prompt; implement context management or move the instruction to user messages
C) The model was fine-tuned on medical data that overrides the system prompt
D) The temperature is too high, causing the model to deviate

---

**Question 17**

A Prompt Flow has been deployed as an endpoint. The team wants to automatically track which documents were retrieved, which chunks were used, and what the model's intermediate reasoning was for each request.

What should you enable?

A) Azure Monitor custom metrics
B) Tracing in Azure AI Foundry
C) Content filter logging
D) Azure Application Insights only

---

**Question 18**

A content team uses DALL-E 3 to generate marketing images. They want all images to be in "hd" quality and in landscape orientation for website banners.

Which API parameters achieve this?

A) quality="hd", size="1024x1024", style="vivid"
B) quality="hd", size="1792x1024", n=1
C) quality="standard", size="1024x1792", n=1
D) quality="hd", size="1792x1024", n=3

---

**Question 19**

A company wants to use Azure OpenAI with their product catalogue data. The catalogue has 10,000 products and is updated every 6 hours. Total size is 150MB. They want users to ask natural language questions about products.

Why is fine-tuning the WRONG approach here?

A) Fine-tuning doesn't support product data
B) Fine-tuning creates a static knowledge snapshot; with 6-hour updates, the model would be outdated between training runs
C) Fine-tuning costs too much for 10,000 products
D) Fine-tuning requires more than 10,000 training examples

---

**Question 20**

An enterprise AI team is building a solution where one LLM validates the output of another LLM before returning results to the user. If the validator detects an error, the generator is prompted to retry.

Which agentic pattern does this implement?

A) RAG (Retrieval-Augmented Generation)
B) Prompt chaining with static templates
C) Reflection — the agent critiques and improves its own outputs
D) Multi-agent orchestration with separate agent roles

---

**Question 21**

You need to process images alongside text in Azure OpenAI. A user submits a photo of a product with the question "Is this product safe for children under 3?"

Which model and request format should you use?

A) GPT-4 Turbo with text description of the image
B) GPT-4o with multimodal message containing image_url and text content types
C) DALL-E 3 with the image as a reference
D) Azure Vision for image analysis, then pass the caption to GPT-4

---

## Domain 3: Agentic Solutions (~4 questions)

---

**Question 22**

A healthcare insurer needs an AI agent that: reviews incoming claims, extracts patient and procedure information, checks against policy rules, flags inconsistencies, and drafts approval/denial recommendations — all within 30 seconds.

Which Foundry Agent Service tool is most critical for this?

A) Code interpreter to run Python scripts
B) Custom function calling to invoke the policy rules API
C) File search to search uploaded policy documents
D) Azure AI Search to query the claims database

---

**Question 23**

A Semantic Kernel multi-agent solution uses an orchestrator to route tasks to specialist agents. During testing, the orchestrator sometimes sends tasks to the wrong specialist agent.

What is the most effective fix?

A) Increase the model temperature for the orchestrator
B) Add more specialist agents to handle edge cases
C) Improve orchestrator instructions with clearer routing criteria and examples of which tasks go to which specialist
D) Enable Human-in-the-Loop for all routing decisions

---

**Question 24**

You need to build a Foundry Agent Service agent that can execute Python code to calculate financial metrics from uploaded Excel files and generate charts.

Which built-in tool should you enable?

A) File search
B) Function calling
C) Code interpreter
D) Azure AI Search

---

**Question 25**

An autonomous agent built with Foundry Agent Service needs to send emails to customers after completing order processing. During testing, the agent sends emails before fully completing its analysis, causing customer confusion.

What should you fix?

A) Reduce the agent's max iterations
B) Move the email function to be the last tool defined in the tool list
C) Add explicit ordering in the agent's instructions: "Only send email after all analysis steps are complete and verified"
D) Increase the model's temperature to improve planning

---

## Domain 4: Computer Vision (~6 questions)

---

**Question 26**

A healthcare company processes thousands of medical forms with fixed checkboxes and standardized field positions. They need to extract whether checkboxes are checked and the text in each field.

Which Document Intelligence model type is best?

A) Prebuilt General Document model
B) Custom Template model (form recognition)
C) Custom Neural model
D) Azure Vision OCR with Layout feature

---

**Question 27**

A retail chain wants to analyze store shelves to identify which products are present, their positions, and whether shelves are fully stocked. The analysis runs on photos taken by store employees on mobile phones.

Which solution is most appropriate?

A) Azure Vision in Foundry Tools — Objects feature with prebuilt models
B) Custom Vision — Object detection trained on the company's specific products
C) Azure Document Intelligence — Layout model
D) Azure AI Video Indexer — object detection feature

---

**Question 28**

You are analyzing the results of a Custom Vision image classification model. The model has 5 classes. The evaluation shows: overall Precision=0.89, Recall=0.89, but one class (Class_C) has Precision=0.45, Recall=0.92.

What does this indicate about Class_C?

A) The model rarely detects Class_C instances
B) The model frequently confuses other classes with Class_C (high false positive rate for Class_C)
C) Class_C images are too blurry to classify
D) Class_C needs fewer training images to reduce overfitting

---

**Question 29**

A media company needs to search for moments in their video archive where specific public figures appear on screen. They have 100,000 hours of video.

Which service and feature addresses this?

A) Azure Vision in Foundry Tools with People detection
B) Azure AI Video Indexer with face identification (requires additional approval)
C) Custom Vision trained on celebrity faces
D) Azure AI Face API — identification feature (requires additional approval)

---

**Question 30**

You need to extract readable text from scanned historical documents where the paper is degraded and the handwriting is faded. Some pages also have printed text alongside handwritten annotations.

Which Azure service and feature handles this?

A) Document Intelligence — General Document model
B) Azure Vision — OCR (Read API) with printed and handwritten text support
C) Document Intelligence — Layout model
D) Azure AI Language — text extraction

---

**Question 31**

A factory's computer vision system detects defects but the model was trained only on images taken during daytime with bright lighting. The factory now runs 24/7. Night shift defect detection accuracy is much lower.

What is the most effective fix?

A) Increase the confidence threshold at night
B) Add more training images captured under night-shift lighting conditions and retrain
C) Switch from Custom Vision to Azure Vision built-in object detection
D) Deploy a second model specifically for night shift

---

## Domain 5: NLP (~9 questions)

---

**Question 32**

A global e-commerce platform needs to analyze customer reviews written in 50+ different languages and determine the overall sentiment for each product. The solution must require no language-specific configuration.

Which service handles this automatically?

A) CLU with language-specific intent definitions
B) Azure AI Language sentiment analysis with automatic language detection
C) Azure Translator with sentiment analysis plugin
D) Custom text classification model trained per language

---

**Question 33**

A legal firm receives contracts as scanned PDFs. They need to extract party names, contract dates, and payment amounts, then translate the content to English if it's in another language.

What is the correct sequence of Azure services?

A) Azure Translator → Azure AI Language NER
B) Azure Document Intelligence (Layout) → Azure Translator → Azure AI Language NER
C) Azure AI Language NER → Azure Translator → Document Intelligence
D) Azure Vision OCR → CLU → Azure Translator

---

**Question 34**

Your CLU model handles hotel booking. Evaluation shows the intent `ModifyReservation` has low F1 (0.58) despite 60 training utterances. Other intents have F1 > 0.85.

What is most likely causing the low F1 for `ModifyReservation`?

A) The intent needs more than 200 utterances to train correctly
B) The utterances for ModifyReservation overlap significantly with another intent (e.g., CancelReservation); add more distinct utterances and review overlapping examples
C) The entity extraction for dates is failing
D) The model needs to be deployed to a production slot

---

**Question 35**

You need to build an SSML response that: uses a female neural voice, pauses 1 second between sentences, and reads phone numbers digit-by-digit (e.g., "5-5-5-1-2-3-4" instead of "five hundred fifty five thousand...").

Which SSML elements are required?

A) `<voice>`, `<break time="1s"/>`, `<say-as interpret-as="telephone"/>`
B) `<voice>`, `<prosody rate="slow"/>`, `<emphasis level="strong"/>`
C) `<voice>`, `<mark/>`, `<sub alias="..."/>`
D) `<audio>`, `<break/>`, `<phoneme/>`

---

**Question 36**

A company builds a multilingual custom translation model for technical manuals. After training on 5,000 sentence pairs, the BLEU score is 28 (target: 45+). Training data is English to French.

What is the most effective improvement?

A) Switch to a different Azure region for better translation performance
B) Add more high-quality parallel sentence pairs (aim for 50,000+) and ensure domain-specific terminology is well-represented
C) Enable document translation mode instead of text translation
D) Reduce the training data to 1,000 highest-quality pairs

---

**Question 37**

A user says to your voice assistant: "Set an alarm for tomorrow morning." The assistant correctly transcribes the speech but doesn't understand the intent. The assistant uses Azure Speech for STT and needs intent extraction.

What should you integrate?

A) Azure AI Language — Key Phrase Extraction
B) CLU (Conversational Language Understanding) — connected to Azure Speech Intent Recognition
C) Custom Question Answering
D) Azure Translator with language detection

---

**Question 38**

A knowledge base for an insurance company FAQ is built with Custom Question Answering. Users often ask follow-up questions like "Can you tell me more about that?" after an initial answer. The bot doesn't understand these follow-up references.

What should you implement?

A) Enable entity recognition on all Q&A pairs
B) Multi-turn conversations with follow-up prompts configured for each Q&A pair
C) Add chit-chat personality to the knowledge base
D) Deploy the knowledge base to multiple regions

---

**Question 39**

An accessibility application needs to read financial reports aloud. The reports contain: tables with numbers, abbreviations like "YoY" and "Q3", and currency values. The text-to-speech output must sound natural and correct.

Which SSML elements address: abbreviations, numbers-as-currency, and table pause between cells?

A) `<say-as interpret-as="spell-out">` for abbreviations, `<say-as interpret-as="currency">` for money, `<break/>` between cells
B) `<phoneme>` for abbreviations, `<prosody>` for currency, `<mark/>` between cells
C) `<sub>` for abbreviations, `<emphasis>` for currency, `<break/>` between cells
D) `<lang>` for abbreviations, `<p>` for numbers, `<s>` between cells

---

**Question 40**

A company exports their Custom Question Answering knowledge base to share with a partner organization that uses a different QA platform.

Which format is the knowledge base exported in?

A) JSON
B) XML
C) TSV (tab-separated values)
D) Parquet

---

## Domain 6: Knowledge Mining (~10 questions)

---

**Question 41**

Your Azure AI Search index has 5 million documents. Users need to search using natural language queries like "recent announcements about product recalls" and get the most relevant results — not just keyword matches. The search must be fast and cost-effective.

Which configuration achieves this?

A) Full-text Lucene query with field boosting
B) Semantic ranker on Standard S1 tier with a semantic configuration defining key fields
C) Vector search with embeddings for all 5 million documents
D) OData filter with date ranges

---

**Question 42**

During your AI Search indexer run, you notice that 15% of documents are being skipped. The indexer log shows errors parsing certain PDF files.

What is the most appropriate action?

A) Increase the indexer's maxFailedItems threshold to skip all failing documents silently
B) Investigate the parsing errors; apply the Document Extraction skill and check for corrupted/password-protected PDFs
C) Delete and recreate the indexer to start fresh
D) Change the data source to Azure SQL instead of Blob Storage

---

**Question 43**

A business intelligence team needs to analyze patterns in extracted entities (people, organizations, dates) from 500,000 indexed documents. They want to run SQL-like queries on the enriched data.

What should you configure in your knowledge store?

A) Object projections to Azure Blob Storage
B) File projections to Azure File Share
C) Table projections to Azure Table Storage with entity data in rows
D) Index projections back to Azure AI Search

---

**Question 44**

You have a Document Intelligence solution that processes expense reports. The reports vary by department — some departments use a table format while others use a list format. Accuracy is poor across all departments.

What is the best solution?

A) Use prebuilt Receipt model for all departments
B) Train one Custom Template model on all layouts
C) Train separate Custom Neural models per department layout and compose them
D) Use a single Custom Neural model trained on all department layouts

---

**Question 45**

A pharmaceutical company has compound identifiers scattered throughout research papers. The identifiers follow the pattern "CPD-[0-9]{6}" (e.g., CPD-123456). They need these extracted during AI Search indexing.

Which type of custom skill should you implement?

A) A built-in Key Phrase Extraction skill
B) A built-in NER skill with custom entity definitions
C) A custom Web API skill (Azure Function) using regex to extract CPD identifiers
D) A built-in Entity Linking skill

---

**Question 46**

Your vector search implementation returns irrelevant results. The embedding model used for indexing was `text-embedding-ada-002` (1536 dimensions). The query embedding is generated using `text-embedding-3-large` (3072 dimensions).

What is the problem and fix?

A) Query embeddings should be generated in real-time; fix the caching layer
B) Embeddings from different models are not compatible; use the same embedding model for both indexing and querying
C) Increase k_nearest_neighbors from 5 to 50
D) Switch to semantic search instead of vector search

---

**Question 47**

An organization needs to build a composed Document Intelligence model. They have existing custom models:
- `model-receipts-v2` (trained, published)
- `model-invoices-v3` (trained, not published)
- `model-contracts-v1` (trained, published)

Which models can be included in the composed model?

A) All three models
B) Only `model-receipts-v2` and `model-contracts-v1` (published models only)
C) Only `model-invoices-v3` (the most recently trained)
D) Any custom model, regardless of publish status

---

**Question 48**

A company's Azure AI Search knowledge store captures enriched documents. After 6 months, the team realizes they never configured projections for images extracted from PDFs.

What projection type stores binary image files?

A) Table projection
B) Object projection (JSON)
C) File projection
D) Index projection

---

**Question 49**

A startup builds a content moderation system using Azure AI Search to index user-generated content. They need to filter out documents containing sensitive words before they appear in any search results.

Which Azure AI Search feature achieves this during indexing?

A) Index analyzer with stop word filters
B) OData filter on the query
C) A skillset with a custom skill that flags and excludes sensitive content
D) Semantic ranker with negative boosting

---

**Question 50**

A team has a working Azure AI Search implementation. They want to add a feature where users can find products by uploading an image of a similar product (visual search). The image is analyzed and results are returned based on visual similarity.

Which additional components are required?

A) Azure AI Vision for image tagging + text search in the index
B) Azure OpenAI embeddings applied to images + vector fields in the index (using multimodal embeddings)
C) Custom Vision classifier + OData category filter
D) Azure AI Video Indexer + semantic search

---

## End of Mock Exam 2

**Check your answers:** `answer-keys/mock-exam-02-answers.md`

**Scoring Guide**:
| Correct | Score | Result |
|---------|-------|--------|
| 50 | 1000 | Perfect |
| 45–49 | 900–980 | Excellent |
| 40–44 | 800–880 | Good pass |
| 35–39 | 700–780 | Borderline pass |
| 30–34 | 600–680 | More study needed |
| < 30 | < 600 | Significant gaps — review all domain guides |

**After both mocks**: Compare your weak areas between Exam 1 and Exam 2. Consistently missed domains need deeper study using the `docs/domain-0X-*.md` guides and the `resources/service-selection-guide.md`.
