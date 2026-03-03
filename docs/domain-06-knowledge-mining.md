# Domain 6: Implement Knowledge Mining and Information Extraction Solutions
## Weight: 15–20%

---

## Overview

The most component-heavy domain. Master the Azure AI Search pipeline (index → indexer → skillset → knowledge store), Document Intelligence model types, and the newer Content Understanding service. Expect detailed scenario-based questions.

---

## 6.1 Azure AI Search

### Architecture Overview

```
Data Source
(Blob, SQL, Cosmos DB, SharePoint)
     ↓
  Indexer
(crawls data source on schedule)
     ↓
  Skillset  ←── Custom Skills (Azure Function)
(AI enrichment: OCR, NER, translation...)
     ↓
   Index                    Knowledge Store
(searchable fields)     (persisted enrichments → Storage)
     ↑
  Queries
(simple, Lucene, OData, semantic, vector)
```

### Component Roles

| Component | Description | Key Config |
|-----------|-------------|-----------|
| **Index** | Schema defining searchable fields | Field types, analyzers, retrievable/searchable flags |
| **Data source** | Connection to raw data | Connection string, container, query |
| **Indexer** | Scheduled job that processes data source | Schedule, field mappings, skillset reference |
| **Skillset** | Chain of AI enrichment skills | Built-in or custom skills |
| **Knowledge Store** | Persists enriched content to Azure Storage | Projections: file, object, table |

### Built-in AI Skills (No Training Needed)

| Skill | What It Does |
|-------|-------------|
| OCR | Extract text from images |
| Image Analysis | Tags, captions for images |
| Key Phrase Extraction | Important phrases from text |
| Named Entity Recognition | People, orgs, locations |
| Sentiment Analysis | Positive/negative/neutral |
| Language Detection | Detect text language |
| Text Merge | Combine OCR output with original text |
| Document Extraction | Extract content from PDFs/Office |
| Text Split | Split text into smaller chunks |
| Text Translation | Translate field content |
| PII Detection | Find and mask personal data |

### Custom Skills

For processing not covered by built-in skills:

```python
# Custom skill = Azure Function that receives/returns JSON in this format:
# Input:
{
  "values": [
    {"recordId": "r1", "data": {"text": "input text here"}}
  ]
}

# Output:
{
  "values": [
    {"recordId": "r1", "data": {"customOutput": "processed result"}}
  ]
}
```

**Exam rule**: "Need specialized processing not in built-in skills" = **Custom skill (Azure Function)**

### Query Syntax Types

| Type | Syntax | Use When |
|------|--------|---------|
| Simple | Default keyword matching | Basic search |
| Lucene | Full Lucene (`queryType=full`) | Regex, fuzzy, proximity, boosting |
| OData filter | `$filter=field eq 'value'` | Pre-filter before searching |
| Semantic | `queryType=semantic` | Natural language ranking + captions |
| Vector | `vectors=[{...}]` | Similarity search with embeddings |
| Hybrid | Keyword + vector combined | Best recall + precision |

### Query Examples

```
Simple:    "azure ai search"
Lucene:    "azure~" (fuzzy) | "azure ai"~3 (proximity) | /azur*/ (regex)
OData:     $filter=category eq 'tech' and price lt 100
Semantic:  Works on Standard S1+ tier; returns captions and answers
Vector:    Requires an embedding field in the index
```

### Semantic Search Requirements

- Requires **Standard tier or higher** (not Free or Basic)
- Requires a **semantic configuration** defining which fields to use
- Returns: ranked results + semantic captions + semantic answers
- **Exam gotcha**: Semantic search is NOT available on Free (F) tier

### Vector Search

```python
from azure.search.documents.models import VectorizedQuery

vector_query = VectorizedQuery(
    vector=query_embedding,      # Float array from embedding model
    k_nearest_neighbors=5,
    fields="contentVector"       # Must be a Collection(Edm.Single) field
)

results = search_client.search(
    search_text=None,            # None = pure vector search
    vector_queries=[vector_query],
    select=["title", "content"]
)
```

### Knowledge Store Projections

| Projection Type | Output Format | Best For |
|----------------|--------------|---------|
| Object projection | JSON blob per document | Downstream ML/analysis |
| File projection | Binary files (images extracted from docs) | Image processing |
| Table projection | Structured rows in Azure Table Storage | Power BI, Excel analysis |

---

## 6.2 Azure Document Intelligence in Foundry Tools

### Prebuilt Models (No Training Required)

| Model | Extracts | Example |
|-------|---------|---------|
| Invoice | Vendor, items, total, tax, dates | AP automation |
| Receipt | Merchant, items, total, date | Expense reports |
| ID Document | Name, DOB, ID number, expiry | KYC verification |
| Business Card | Name, company, phone, email | Contact import |
| W-2 | Employee info, tax amounts | Tax processing |
| Contract | Parties, dates, clauses | Legal review |
| Layout | Tables, paragraphs, reading order | Document structure |
| General Document | Key-value pairs from any document | Generic extraction |

### Custom Models

| Model Type | Best For | Layout Requirement |
|-----------|---------|------------------|
| **Template model** | Fixed-layout forms (same structure always) | Consistent position |
| **Neural model** | Variable-layout documents (structure varies) | Flexible |
| **Composed model** | Multiple document types routed automatically | Mixed input |

**Decision rule**:
- All invoices look identical → **Template model**
- Invoices from different vendors (different layouts) → **Neural model**
- Mix of invoices + receipts + contracts → **Composed model**

### Training Custom Models

```python
from azure.ai.formrecognizer import DocumentModelAdministrationClient
from azure.identity import DefaultAzureCredential

admin_client = DocumentModelAdministrationClient(
    endpoint=os.environ["DOC_INTELLIGENCE_ENDPOINT"],
    credential=DefaultAzureCredential()
)

# Build a custom model from labeled training data in Blob Storage
poller = admin_client.begin_build_document_model(
    build_mode="template",  # or "neural"
    blob_container_url=os.environ["TRAINING_BLOB_URL"],
    model_id="my-invoice-model",
    description="Custom invoice extractor"
)
model = poller.result()
print(f"Model ID: {model.model_id}, Status: {model.api_version}")
```

### Analyzing Documents

```python
from azure.ai.formrecognizer import DocumentAnalysisClient

client = DocumentAnalysisClient(
    endpoint=os.environ["DOC_INTELLIGENCE_ENDPOINT"],
    credential=DefaultAzureCredential()
)

# Use prebuilt invoice model
with open("invoice.pdf", "rb") as f:
    poller = client.begin_analyze_document("prebuilt-invoice", f)
result = poller.result()

for invoice in result.documents:
    vendor = invoice.fields.get("VendorName")
    total = invoice.fields.get("InvoiceTotal")
    print(f"Vendor: {vendor.value}, Total: {total.value.amount} {total.value.currency_symbol}")
```

### Composed Models

```python
# Combine multiple custom models into one
poller = admin_client.begin_compose_model(
    component_model_ids=["invoice-model-v1", "receipt-model-v1", "contract-model-v1"],
    model_id="combined-document-model"
)
composed = poller.result()
# Now use combined-document-model — it routes to best sub-model automatically
```

---

## 6.3 Azure Content Understanding in Foundry Tools

Newer service (Dec 2025 exam). Multi-modal document processing pipeline.

### Capabilities

| Capability | Description |
|-----------|-------------|
| OCR pipeline | Extract text from images and scanned documents |
| Document summarization | Generate summaries of long documents |
| Classification | Categorize documents by type |
| Attribute detection | Detect document-level attributes |
| Entity extraction | Extract named entities |
| Table extraction | Extract structured tables |
| Multi-modal ingestion | Process documents, images, video, and audio together |

### When to Use Content Understanding vs. Document Intelligence

| Factor | Document Intelligence | Content Understanding |
|--------|----------------------|----------------------|
| Primary use | Extract specific fields/values | Understand and summarize content |
| Input types | Documents, forms | Documents + images + video + audio |
| Output | Structured field extraction | Summaries, classifications, insights |
| Custom training | Yes (template/neural) | Via analyzer configuration |

**Exam rule**: "Process audio recordings + PDFs together in one pipeline" = **Content Understanding**

---

## Practice Questions — Domain 6

**Q1**: A law firm receives invoices from 200 different vendors. Each vendor's invoice has a different layout, different field positions, and some use tables while others use line items. The firm needs to extract vendor name, total amount, and line items automatically. Which Document Intelligence model should you use?

A) Prebuilt Invoice model
B) Custom Template model
C) Custom Neural model
D) Composed model

**Answer: C** — Neural models handle variable layouts. The prebuilt Invoice model (A) works but may miss firm-specific fields. Template models (B) require consistent layouts. Composed (D) is for mixed document types, not layout variation within one type.

---

**Q2**: Your Azure AI Search solution needs to extract text from images embedded in PDF files during indexing. Which built-in skills should you include in your skillset?

A) Key Phrase Extraction + Text Merge
B) OCR + Text Merge
C) Image Analysis + Text Split
D) Document Extraction + Language Detection

**Answer: B** — OCR extracts text from images; Text Merge combines the OCR output with the original document text into a unified content field for indexing. Key Phrase Extraction (A) doesn't extract from images. Image Analysis (C) creates tags, not full text. Document Extraction (D) doesn't handle embedded images.

---

**Q3**: A business intelligence team needs to run SQL queries against enriched content from a Azure AI Search knowledge mining pipeline. Which knowledge store projection type should you configure?

A) File projection
B) Object projection
C) Table projection
D) Index projection

**Answer: C** — Table projections store enriched content in Azure Table Storage in a structured row/column format that BI tools and SQL-like query tools can access. File (A) is for binary files. Object (B) is JSON blobs. Index projection (D) is not a knowledge store type.

---

## Related Documentation

- [Azure AI Search documentation](https://learn.microsoft.com/en-us/azure/search/)
- [Azure Document Intelligence documentation](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/)
- [Azure Content Understanding](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/)
- [Knowledge Store projections](https://learn.microsoft.com/en-us/azure/search/knowledge-store-concept-intro)
- [Custom skills in Azure AI Search](https://learn.microsoft.com/en-us/azure/search/cognitive-search-custom-skill-interface)
