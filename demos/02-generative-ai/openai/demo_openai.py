"""
AI-102 Domain 2 Demo: Implement Generative AI Solutions
--------------------------------------------------------
Demonstrates:
- Azure OpenAI chat completions (GPT-4o)
- Key parameters: temperature, max_tokens, system prompt
- DALL-E image generation
- RAG pattern: query Azure AI Search + ground OpenAI response

Prerequisites:
    pip install openai azure-search-documents azure-identity

Environment variables:
    AZURE_OPENAI_ENDPOINT=https://your-openai.openai.azure.com
    AZURE_OPENAI_DEPLOYMENT=gpt-4o
    AZURE_SEARCH_ENDPOINT=https://your-search.search.windows.net
    AZURE_SEARCH_INDEX=your-index-name
"""

import os
from openai import AzureOpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizedQuery


# ──────────────────────────────────────────────────────────────
# 1. Azure OpenAI — Chat Completions
# ──────────────────────────────────────────────────────────────
def create_openai_client() -> AzureOpenAI:
    """Authenticate with Managed Identity — no API keys stored."""
    token_provider = get_bearer_token_provider(
        DefaultAzureCredential(),
        "https://cognitiveservices.azure.com/.default"
    )
    return AzureOpenAI(
        azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
        azure_ad_token_provider=token_provider,
        api_version="2024-10-21"
    )


def chat_completion_demo(client: AzureOpenAI) -> None:
    """
    Demonstrate chat completions with key parameters.
    
    AI-102 Exam Key Parameters:
    - temperature: 0 = deterministic, 2 = very creative
    - max_tokens: limits response length
    - top_p: nucleus sampling (alternative to temperature)
    - frequency_penalty: reduces repetition
    - presence_penalty: encourages new topics
    """
    print("\n--- Chat Completion Demo ---")

    response = client.chat.completions.create(
        model=os.environ.get("AZURE_OPENAI_DEPLOYMENT", "gpt-4o"),
        messages=[
            {
                "role": "system",
                "content": "You are a helpful Azure AI assistant. Answer concisely."
            },
            {
                "role": "user",
                "content": "What is the difference between Azure AI Search semantic search and vector search?"
            }
        ],
        temperature=0.3,      # Lower = more deterministic (good for factual Q&A)
        max_tokens=500,        # Limit response length
        frequency_penalty=0.1  # Slight penalty on repeated phrases
    )

    print(f"Response: {response.choices[0].message.content}")
    print(f"Tokens used: {response.usage.total_tokens}")


# ──────────────────────────────────────────────────────────────
# 2. DALL-E Image Generation
# ──────────────────────────────────────────────────────────────
def dalle_demo(client: AzureOpenAI) -> None:
    """Generate an image with DALL-E 3."""
    print("\n--- DALL-E Image Generation Demo ---")

    response = client.images.generate(
        model="dall-e-3",
        prompt="A professional diagram showing Azure AI services connected by arrows, minimalist style",
        size="1024x1024",
        quality="standard",
        n=1
    )

    image_url = response.data[0].url
    print(f"Generated image URL: {image_url}")
    print("Note: DALL-E 3 generates 1 image per request (n=1 only)")


# ──────────────────────────────────────────────────────────────
# 3. RAG Pattern — Retrieval-Augmented Generation
# ──────────────────────────────────────────────────────────────
def rag_demo(openai_client: AzureOpenAI, query: str) -> str:
    """
    Implement the RAG pattern:
    1. Generate embedding for the user query
    2. Search Azure AI Search with vector similarity
    3. Include retrieved context in the prompt
    4. Generate a grounded response
    
    This is a core AI-102 exam topic — know all 4 steps!
    """
    print(f"\n--- RAG Demo for query: '{query}' ---")

    # Step 1: Generate embedding for the query
    embedding_response = openai_client.embeddings.create(
        model="text-embedding-ada-002",
        input=query
    )
    query_vector = embedding_response.data[0].embedding
    print(f"Generated embedding: {len(query_vector)}-dimensional vector")

    # Step 2: Search Azure AI Search with vector similarity
    search_endpoint = os.environ.get("AZURE_SEARCH_ENDPOINT")
    search_index = os.environ.get("AZURE_SEARCH_INDEX", "documents")

    retrieved_context = ""
    if search_endpoint:
        search_client = SearchClient(
            endpoint=search_endpoint,
            index_name=search_index,
            credential=DefaultAzureCredential()
        )

        # Hybrid search: keyword + vector
        vector_query = VectorizedQuery(
            vector=query_vector,
            k_nearest_neighbors=3,
            fields="contentVector"
        )

        results = search_client.search(
            search_text=query,         # Keyword part
            vector_queries=[vector_query],  # Vector part
            select=["title", "content"],
            top=3
        )

        contexts = []
        for result in results:
            contexts.append(f"[{result['title']}]: {result['content']}")
        retrieved_context = "\n\n".join(contexts)
        print(f"Retrieved {len(contexts)} relevant document chunks")
    else:
        # Simulated context for demo purposes
        retrieved_context = "[Demo Context]: Azure AI Search supports keyword, semantic, vector, and hybrid search."
        print("(Using simulated context — set AZURE_SEARCH_ENDPOINT for real demo)")

    # Step 3 & 4: Augment prompt with context and generate grounded response
    grounded_response = openai_client.chat.completions.create(
        model=os.environ.get("AZURE_OPENAI_DEPLOYMENT", "gpt-4o"),
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful assistant. Answer the user's question using ONLY "
                    "the provided context. If the context doesn't contain enough information, "
                    "say so. Do not use your general knowledge."
                )
            },
            {
                "role": "user",
                "content": f"Context:\n{retrieved_context}\n\nQuestion: {query}"
            }
        ],
        temperature=0,  # Zero for factual, grounded responses
        max_tokens=500
    )

    answer = grounded_response.choices[0].message.content
    print(f"\nGrounded Answer: {answer}")
    return answer


# ──────────────────────────────────────────────────────────────
# Main
# ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    client = create_openai_client()

    print("=== AI-102 Domain 2: Generative AI Demo ===")

    # 1. Chat completion
    chat_completion_demo(client)

    # 2. RAG pattern
    rag_demo(client, "What types of search does Azure AI Search support?")

    # 3. DALL-E (uncomment if you have DALL-E deployment)
    # dalle_demo(client)

    print("\n✅ Domain 2 demo complete!")
    print("\nKey AI-102 exam reminders:")
    print("  - temperature=0 for deterministic/factual responses")
    print("  - RAG = embedding → vector search → augmented prompt → grounded response")
    print("  - Always use Managed Identity (DefaultAzureCredential) — no stored keys")
    print("  - DALL-E 3 only supports n=1 (single image per request)")
