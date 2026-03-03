# Demo: Domain 6 — Knowledge Mining and Information Extraction

## What This Demo Covers

### `demo_search.py`
- Azure AI Search pipeline architecture (index → indexer → skillset → knowledge store)
- All built-in cognitive skills
- Query types: simple, Lucene, OData, semantic, vector, hybrid
- Knowledge store projection types

### `demo_doc_intelligence.py`
- All prebuilt models with use cases
- Template vs Neural vs Composed model decision guide
- Custom model training workflow
- Simulated extraction results with confidence scores

## Running Without Azure (Simulation Mode)

```bash
python demo_search.py
python demo_doc_intelligence.py
```

## Running With Azure (Real Mode)

```bash
pip install azure-search-documents azure-ai-formrecognizer azure-identity

export AZURE_SEARCH_ENDPOINT="https://your-search.search.windows.net"
export AZURE_SEARCH_INDEX="your-index-name"
export DOC_INTELLIGENCE_ENDPOINT="https://your-docint.cognitiveservices.azure.com"
```

## Critical Exam Decisions

### Document Intelligence Model Selection

```
Is there a prebuilt model? → Use it (no training needed)
  ↓ No
Does layout vary? → Neural model
  ↓ No
Fixed layout? → Template model
  ↓
Multiple document types? → Composed model
```

### Azure AI Search Query Selection

| Need | Query Type |
|------|-----------|
| Keyword matching | Simple |
| Fuzzy, regex, proximity | Lucene (full) |
| Filter by field value | OData filter |
| Natural language ranking | Semantic (S1+ tier only!) |
| Find similar meaning | Vector |
| Best of both | Hybrid |

### Knowledge Store Projection Types

| Output needed | Projection |
|--------------|-----------|
| JSON blobs for downstream processing | Object |
| Binary files (images from PDFs) | File |
| Rows/columns for Power BI / SQL | Table |
