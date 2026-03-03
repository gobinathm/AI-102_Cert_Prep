"""
AI-102 Domain 6 Demo: Azure AI Search and Knowledge Mining
-----------------------------------------------------------
Demonstrates:
- AI Search pipeline: index, indexer, skillset, knowledge store
- Query types: simple, Lucene, OData filter, semantic, vector, hybrid
- Knowledge store projections
- Skillset with built-in skills

Runs in SIMULATION MODE if AZURE_SEARCH_ENDPOINT is not set.

Prerequisites (real mode):
    pip install azure-search-documents azure-identity

Environment variables:
    AZURE_SEARCH_ENDPOINT=https://your-search.search.windows.net
    AZURE_SEARCH_INDEX=your-index-name
    AZURE_OPENAI_ENDPOINT=https://your-openai.openai.azure.com  (for vector search)
"""

import os
import json

SIMULATION_MODE = not os.environ.get("AZURE_SEARCH_ENDPOINT")


# ──────────────────────────────────────────────────────────────
# AI Search Index Schema (Exam Critical)
# ──────────────────────────────────────────────────────────────
INDEX_SCHEMA = {
    "name": "documents-index",
    "fields": [
        {"name": "id", "type": "Edm.String", "key": True, "retrievable": True},
        {"name": "title", "type": "Edm.String", "searchable": True, "retrievable": True,
         "analyzer": "en.microsoft"},
        {"name": "content", "type": "Edm.String", "searchable": True, "retrievable": True},
        {"name": "category", "type": "Edm.String", "filterable": True, "facetable": True},
        {"name": "date", "type": "Edm.DateTimeOffset", "sortable": True, "filterable": True},
        {"name": "sentiment", "type": "Edm.Double", "retrievable": True},
        {"name": "key_phrases", "type": "Collection(Edm.String)", "searchable": True},
        {"name": "entities", "type": "Collection(Edm.String)", "retrievable": True},
        # Vector field for semantic/vector search
        {"name": "contentVector", "type": "Collection(Edm.Single)",
         "dimensions": 1536, "vectorSearchProfile": "my-vector-profile"}
    ]
}

# ──────────────────────────────────────────────────────────────
# Skillset Definition (Exam Critical — Know Built-in Skills)
# ──────────────────────────────────────────────────────────────
SKILLSET = {
    "name": "document-skillset",
    "skills": [
        {
            "@odata.type": "#Microsoft.Skills.Vision.OcrSkill",
            "name": "ocr-skill",
            "description": "Extract text from images embedded in documents",
            "inputs": [{"name": "image", "source": "/document/normalized_images/*"}],
            "outputs": [{"name": "text", "targetName": "extractedText"}]
        },
        {
            "@odata.type": "#Microsoft.Skills.Text.MergeSkill",
            "name": "merge-skill",
            "description": "Merge OCR text with original document text",
            "inputs": [
                {"name": "text", "source": "/document/content"},
                {"name": "itemsToInsert", "source": "/document/normalized_images/*/extractedText"}
            ],
            "outputs": [{"name": "mergedText", "targetName": "merged_content"}]
        },
        {
            "@odata.type": "#Microsoft.Skills.Text.KeyPhraseExtractionSkill",
            "name": "keyphrases-skill",
            "inputs": [{"name": "text", "source": "/document/merged_content"}],
            "outputs": [{"name": "keyPhrases", "targetName": "key_phrases"}]
        },
        {
            "@odata.type": "#Microsoft.Skills.Text.EntityRecognitionSkill",
            "name": "entity-skill",
            "categories": ["Person", "Organization", "Location", "DateTime"],
            "inputs": [{"name": "text", "source": "/document/merged_content"}],
            "outputs": [{"name": "entities", "targetName": "entities"}]
        },
        {
            "@odata.type": "#Microsoft.Skills.Text.SentimentSkill",
            "name": "sentiment-skill",
            "inputs": [{"name": "text", "source": "/document/merged_content"}],
            "outputs": [{"name": "score", "targetName": "sentiment"}]
        },
        {
            # Custom skill — calls your Azure Function
            "@odata.type": "#Microsoft.Skills.Custom.WebApiSkill",
            "name": "custom-classification-skill",
            "description": "Custom document classifier (Azure Function)",
            "uri": "https://myfunctions.azurewebsites.net/api/classify",
            "inputs": [{"name": "text", "source": "/document/merged_content"}],
            "outputs": [{"name": "category", "targetName": "category"}]
        }
    ],
    "knowledgeStore": {
        "storageConnectionString": "DefaultEndpointsProtocol=https;AccountName=...",
        "projections": [
            {
                "objects": [{"storageContainer": "enriched-docs",
                             "source": "/document/merged_content"}],
                "files": [{"storageContainer": "extracted-images",
                           "source": "/document/normalized_images/*"}],
                "tables": [
                    {"tableName": "Documents",
                     "generatedKeyAsRowKey": True,
                     "source": "/document"},
                    {"tableName": "KeyPhrases",
                     "source": "/document/key_phrases/*"}
                ]
            }
        ]
    }
}


def demo_pipeline_concepts():
    """Show the AI Search pipeline architecture."""
    print("\n--- Azure AI Search Pipeline Architecture ---")
    print("""
  ┌─────────────┐    ┌─────────────┐    ┌─────────────────────┐
  │  Data Source │───▶│   Indexer   │───▶│  Skillset           │
  │ (Blob/SQL/  │    │ (scheduled) │    │  1. OCR             │
  │  CosmosDB)  │    │             │    │  2. Text Merge      │
  └─────────────┘    └─────────────┘    │  3. Key Phrases     │
                                        │  4. NER             │
                                        │  5. Sentiment       │
                                        │  6. Custom Skill ───┼──▶ Azure Function
                                        └─────────┬───────────┘
                                                  │
                          ┌───────────────────────┤
                          │                       │
                          ▼                       ▼
                   ┌────────────┐        ┌─────────────────┐
                   │   Index    │        │ Knowledge Store │
                   │(searchable)│        │ • Object (JSON) │
                   └────────────┘        │ • File (images) │
                          │              │ • Table (rows)  │
                          ▼              └─────────────────┘
                    Queries
    """)

    print("  Built-in Skills (no Azure Function needed):")
    builtin_skills = [
        ("OcrSkill", "Extract text from images"),
        ("MergeSkill", "Combine OCR output with document text"),
        ("KeyPhraseExtractionSkill", "Extract important phrases"),
        ("EntityRecognitionSkill", "Find people, orgs, locations"),
        ("SentimentSkill", "Positive/negative/neutral score"),
        ("LanguageDetectionSkill", "Detect language of text"),
        ("TextSplitSkill", "Split documents into chunks"),
        ("TranslationSkill", "Translate content during indexing"),
        ("DocumentExtractionSkill", "Extract content from PDFs/Office"),
        ("PiiDetectionSkill", "Find and mask PII in content"),
    ]
    for skill, desc in builtin_skills:
        print(f"    {skill:<35} → {desc}")

    print("\n  [EXAM RULE] Need custom processing not in built-in skills?")
    print("  → Use Custom Web API Skill (points to your Azure Function)")


def demo_query_types():
    """
    AI-102: Know all query types and when to use them.
    """
    print("\n--- Azure AI Search Query Types ---")

    queries = [
        {
            "type": "Simple",
            "example": "azure ai certification",
            "use_case": "Default keyword matching — most common",
            "syntax": "search_text='azure ai certification'"
        },
        {
            "type": "Lucene (Full)",
            "example": "azure~ 'ai certification'~3 /azur.*/",
            "use_case": "Fuzzy, proximity, regex, boosting",
            "syntax": "search_text='azure~', query_type='full'"
        },
        {
            "type": "OData Filter",
            "example": "$filter=category eq 'AI' and year gt 2023",
            "use_case": "Pre-filter before scoring — exact conditions",
            "syntax": "filter=\"category eq 'AI' and year gt 2023\""
        },
        {
            "type": "Semantic",
            "example": "What are the benefits of Azure AI?",
            "use_case": "Natural language ranking — requires Standard S1+ tier",
            "syntax": "query_type='semantic', semantic_configuration_name='default'"
        },
        {
            "type": "Vector",
            "example": "[0.12, -0.34, 0.88, ...]  (embedding vector)",
            "use_case": "Conceptual similarity search — finds semantically similar docs",
            "syntax": "vector_queries=[VectorizedQuery(vector=..., fields='contentVector')]"
        },
        {
            "type": "Hybrid",
            "example": "azure ai benefits  + [embedding vector]",
            "use_case": "Best of both: keyword recall + vector precision",
            "syntax": "search_text='azure ai', vector_queries=[...]"
        }
    ]

    for q in queries:
        print(f"\n  {q['type']} Query:")
        print(f"    Example:  {q['example']}")
        print(f"    Use when: {q['use_case']}")
        print(f"    SDK:      {q['syntax']}")

    print("\n  [EXAM KEY GOTCHA] Semantic Search requires Standard S1 or higher tier!")
    print("  [EXAM KEY GOTCHA] Vector field must be Collection(Edm.Single) type")
    print("  [EXAM KEY GOTCHA] Same embedding model MUST be used for indexing AND querying")


def demo_knowledge_store():
    """Show knowledge store projection types."""
    print("\n--- Knowledge Store Projections ---")

    projections = [
        {
            "type": "Object Projection",
            "storage": "Azure Blob Storage (JSON files)",
            "format": "One JSON blob per document with all enrichments",
            "use_case": "Downstream ML processing, data export, application consumption"
        },
        {
            "type": "File Projection",
            "storage": "Azure Blob Storage (binary files)",
            "format": "Extracted images, PDFs in their original binary format",
            "use_case": "Image processing pipeline, computer vision on extracted images"
        },
        {
            "type": "Table Projection",
            "storage": "Azure Table Storage (rows and columns)",
            "format": "Structured tabular data with partition/row keys",
            "use_case": "Power BI analysis, Excel reporting, SQL-like queries"
        }
    ]

    for proj in projections:
        print(f"\n  {proj['type']}:")
        print(f"    Storage:  {proj['storage']}")
        print(f"    Format:   {proj['format']}")
        print(f"    Best for: {proj['use_case']}")

    print("\n  [EXAM SCENARIO] 'BI team needs SQL-like queries on enriched data'")
    print("  → Table Projection to Azure Table Storage")
    print("\n  [EXAM SCENARIO] 'Need to run computer vision on extracted images'")
    print("  → File Projection to Azure Blob Storage")


if __name__ == "__main__":
    print("=== AI-102 Domain 6: Azure AI Search Demo ===")

    if SIMULATION_MODE:
        print("\n[INFO] Running in SIMULATION MODE")
        print("[INFO] Set AZURE_SEARCH_ENDPOINT to run with real Azure resources\n")

    demo_pipeline_concepts()
    demo_query_types()
    demo_knowledge_store()

    print("\n✅ Azure AI Search demo complete!")
    print("\nKey AI-102 reminders:")
    print("  - Index: schema definition (fields, types, searchable/filterable flags)")
    print("  - Indexer: crawls data source on schedule, applies skillset")
    print("  - Skillset: chain of AI enrichment skills (built-in or custom)")
    print("  - Custom skill = Azure Function with JSON in/out")
    print("  - Semantic search requires Standard S1+ tier")
    print("  - Use SAME embedding model for both indexing and querying in vector search")
    print("  - Knowledge Store: object (JSON) / file (binary) / table (rows)")
