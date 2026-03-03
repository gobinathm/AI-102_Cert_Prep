# Demo: Domain 2 — Implement Generative AI Solutions

## What This Demo Covers

### `/openai/demo_openai.py`
- Azure OpenAI chat completions with key parameters
- DALL-E 3 image generation
- RAG pattern (vector search + grounded response)

### `/rag/demo_rag.py`
- Full RAG pipeline: document indexing → query → response
- Hybrid search (keyword + vector)
- Grounded response generation

## Running Without Azure (Simulation Mode)

Both scripts run in simulation mode without Azure credentials:

```bash
# Simulation mode — shows expected outputs
python openai/demo_openai.py
python rag/demo_rag.py
```

## Running With Azure (Real Mode)

```bash
pip install openai azure-search-documents azure-identity

export AZURE_OPENAI_ENDPOINT="https://your-openai.openai.azure.com"
export AZURE_OPENAI_DEPLOYMENT="gpt-4o"
export AZURE_SEARCH_ENDPOINT="https://your-search.search.windows.net"
export AZURE_SEARCH_INDEX="your-index-name"

python openai/demo_openai.py
```

## Key Parameter Reference (Exam Favourite)

| Parameter | Low Value Effect | High Value Effect | Exam Hint |
|-----------|-----------------|------------------|-----------|
| `temperature` (0-2) | Deterministic, repetitive | Creative, random | Use 0 for facts |
| `top_p` (0-1) | Restricted vocabulary | Full vocabulary | Don't use WITH temperature |
| `max_tokens` | Short response | Long response | Limits OUTPUT only |
| `frequency_penalty` (-2 to 2) | Allows repetition | Reduces repetition | Use 0.1-0.5 |
| `presence_penalty` (-2 to 2) | Stays on topic | Explores new topics | Use for exploration |

## RAG Pattern Checklist (Exam Core Topic)

```
Step 1: Index documents
  → Split into chunks (Text Split skill)
  → Generate embeddings (text-embedding-ada-002)
  → Store in Azure AI Search (vector + text fields)

Step 2: Query time
  → User submits question
  → Generate query embedding (SAME model as indexing!)
  → Hybrid search: keyword query + vector similarity
  → Retrieve top-K chunks

Step 3: Generate grounded response
  → Build prompt: "Answer using ONLY this context: {chunks}"
  → Call Azure OpenAI with temperature=0
  → Return response with source citations
```
