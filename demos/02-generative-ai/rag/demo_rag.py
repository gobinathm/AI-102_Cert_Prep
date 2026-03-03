"""
AI-102 Domain 2 Demo: RAG Pattern (Retrieval-Augmented Generation)
------------------------------------------------------------------
Demonstrates the complete RAG pipeline:
1. Index documents with embeddings
2. Query: generate embedding → vector search
3. Retrieve top-K document chunks
4. Generate grounded response

Runs in SIMULATION MODE if environment variables are not set.

Prerequisites (real mode):
    pip install openai azure-search-documents azure-identity

Environment variables:
    AZURE_OPENAI_ENDPOINT=https://your-openai.openai.azure.com
    AZURE_SEARCH_ENDPOINT=https://your-search.search.windows.net
    AZURE_SEARCH_INDEX=your-index-name
"""

import os

SIMULATION_MODE = not os.environ.get("AZURE_OPENAI_ENDPOINT")

# Simulated document chunks that would be in the search index
SIMULATED_DOCUMENTS = [
    {
        "id": "doc1-chunk1",
        "title": "Azure AI Search Overview",
        "content": "Azure AI Search supports four query types: simple, Lucene full-text, "
                   "semantic search (requires Standard S1+), and vector search. Hybrid search "
                   "combines keyword and vector queries for best results.",
        "contentVector": [0.12, -0.34, 0.88]  # Simplified; real vectors are 1536-dim
    },
    {
        "id": "doc1-chunk2",
        "title": "Azure AI Search Pricing",
        "content": "Azure AI Search tiers: Free (50MB, limited features), Basic (2GB), "
                   "Standard S1 (25GB, semantic search enabled), Standard S2 (100GB), S3. "
                   "Semantic search requires at minimum Standard S1 tier.",
        "contentVector": [0.15, -0.30, 0.85]
    },
    {
        "id": "doc2-chunk1",
        "title": "Azure OpenAI Models",
        "content": "Azure OpenAI offers GPT-4o (multimodal, text+vision), GPT-4 Turbo "
                   "(128K context), DALL-E 3 (image generation, n=1 only), Whisper "
                   "(speech-to-text), and text-embedding-ada-002 (1536-dim vectors).",
        "contentVector": [0.05, -0.42, 0.73]
    }
]


def simulate_rag_pipeline(user_query: str):
    """
    Simulate the complete RAG pipeline with step-by-step output.

    AI-102 Exam: Know ALL 4 steps of RAG:
    1. Generate embedding for the user query
    2. Search Azure AI Search using vector similarity
    3. Retrieve top-K document chunks
    4. Augment the prompt with context and generate grounded response
    """
    print(f"\n{'='*60}")
    print(f"RAG PIPELINE SIMULATION")
    print(f"Query: '{user_query}'")
    print(f"{'='*60}")

    # ── Step 1: Generate Query Embedding ──
    print("\n[STEP 1] Generate Query Embedding")
    print(f"  Model: text-embedding-ada-002")
    print(f"  Input: '{user_query}'")
    print(f"  Output: [0.14, -0.32, 0.87, ... ] (1536 dimensions)")
    print(f"  [KEY EXAM FACT] Must use SAME embedding model as was used during indexing!")

    # ── Step 2: Vector Search ──
    print("\n[STEP 2] Vector Search in Azure AI Search")
    print(f"  Index: documents-index")
    print(f"  k_nearest_neighbors: 3")
    print(f"  fields: contentVector")
    print(f"  Also running: keyword search (hybrid)")

    # Simulate search results
    print("\n  Search Results (ranked by relevance):")
    results = [
        {"rank": 1, "score": 0.94, "id": "doc1-chunk1",
         "title": "Azure AI Search Overview"},
        {"rank": 2, "score": 0.89, "id": "doc1-chunk2",
         "title": "Azure AI Search Pricing"},
        {"rank": 3, "score": 0.71, "id": "doc2-chunk1",
         "title": "Azure OpenAI Models"},
    ]
    for r in results:
        print(f"    Rank {r['rank']}: [{r['score']:.2f}] {r['title']} (id: {r['id']})")

    # ── Step 3: Retrieve Chunks ──
    print("\n[STEP 3] Retrieve Top-K Document Chunks")
    retrieved_context = []
    for result in results[:2]:  # Top 2 chunks
        doc = next(d for d in SIMULATED_DOCUMENTS if d["id"] == result["id"])
        retrieved_context.append(f"[{doc['title']}]: {doc['content']}")
        print(f"\n  Chunk from '{doc['title']}':")
        print(f"    '{doc['content'][:100]}...'")

    # ── Step 4: Augmented Prompt ──
    print("\n[STEP 4] Construct Augmented Prompt + Generate Response")

    system_prompt = (
        "You are a helpful assistant. Answer the user's question using ONLY the provided "
        "context. If the context doesn't contain enough information, say so explicitly. "
        "Do not use your general knowledge or training data."
    )
    context_text = "\n\n".join(retrieved_context)
    user_prompt = f"Context:\n{context_text}\n\nQuestion: {user_query}"

    print(f"\n  System prompt: '{system_prompt[:80]}...'")
    print(f"  Parameters: temperature=0 (deterministic for factual Q&A)")
    print(f"  Context: {len(retrieved_context)} document chunks injected")

    # Simulate grounded response
    print(f"\n[GROUNDED RESPONSE]")
    simulated_response = (
        "Azure AI Search supports four query types: simple (basic keyword), Lucene full-text "
        "(fuzzy, regex, proximity), semantic search (natural language ranking, requires Standard "
        "S1+ tier), and vector search (embedding-based similarity). Hybrid search combines both "
        "keyword and vector queries. Note that semantic search requires at minimum the Standard S1 "
        "tier — it is not available on Free or Basic tiers."
    )
    print(f"  {simulated_response}")

    print(f"\n  [WHY temperature=0 for RAG?]")
    print(f"  → We want the model to answer FROM THE CONTEXT, not add creative interpretation")
    print(f"  → temperature=0 = model picks highest-probability token = deterministic and faithful")


def explain_rag_vs_alternatives():
    """Explain when to use RAG vs other approaches."""
    print("\n\n--- RAG vs Fine-tuning vs Prompt Engineering ---")

    comparison = [
        {
            "approach": "Prompt Engineering",
            "cost": "Free",
            "data_required": "None",
            "freshness": "N/A",
            "best_for": "Improve format/style/behavior",
            "worst_for": "Adding new knowledge to the model"
        },
        {
            "approach": "RAG",
            "cost": "Low (index storage + search queries)",
            "data_required": "Document corpus (no labeled data)",
            "freshness": "Real-time (index updated separately)",
            "best_for": "Large knowledge base, dynamic data, minimize hallucination",
            "worst_for": "Domain-specific writing style"
        },
        {
            "approach": "Fine-tuning",
            "cost": "High (GPU training compute)",
            "data_required": "Labeled prompt-completion pairs",
            "freshness": "Static (snapshot at training time)",
            "best_for": "Domain-specific style, consistent format, specialized tone",
            "worst_for": "Dynamic knowledge (data changes frequently)"
        }
    ]

    for approach in comparison:
        print(f"\n  {approach['approach']}:")
        for key, value in approach.items():
            if key != "approach":
                print(f"    {key.replace('_', ' ').title():<20}: {value}")

    print("\n  [EXAM RULE] 'Ground model in company documents' = RAG")
    print("  [EXAM RULE] 'Reduce hallucination from large corpus' = RAG")
    print("  [EXAM RULE] 'Model should write like our brand voice' = Fine-tuning")
    print("  [EXAM RULE] 'Fix response format without changing knowledge' = Prompt Engineering")


if __name__ == "__main__":
    print("=== AI-102 Domain 2: RAG Pattern Demo ===")

    if SIMULATION_MODE:
        print("\n[INFO] Running in SIMULATION MODE")
        print("[INFO] Set AZURE_OPENAI_ENDPOINT and AZURE_SEARCH_ENDPOINT for real mode\n")

    simulate_rag_pipeline("What query types does Azure AI Search support?")
    explain_rag_vs_alternatives()

    print("\n✅ RAG demo complete!")
    print("\nKey AI-102 reminders:")
    print("  - RAG = embedding → vector search → context injection → grounded response")
    print("  - Same embedding model MUST be used for both indexing and querying")
    print("  - temperature=0 for factual, grounded RAG responses")
    print("  - RAG handles dynamic data; fine-tuning creates static knowledge snapshot")
    print("  - Groundedness metric measures if response is supported by retrieved context")
