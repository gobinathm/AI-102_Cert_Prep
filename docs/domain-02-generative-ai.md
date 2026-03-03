# Domain 2: Implement Generative AI Solutions
## Weight: 15–20%

---

## Overview

This domain covers building AI solutions that generate text, images, and code using Azure OpenAI models through Microsoft Foundry. Expect heavy coverage of RAG patterns, prompt engineering, and fine-tuning trade-offs.

---

## 2.1 Build Generative AI Solutions with Microsoft Foundry

### Microsoft Foundry Structure

```
Microsoft Foundry (AI Foundry)
├── Hub (shared infrastructure: networking, security, storage)
│   └── Project (workspace for a specific solution)
│       ├── Model deployments
│       ├── Connections (to AI Search, storage, etc.)
│       ├── Prompt Flows
│       └── Evaluations
```

**Key facts for the exam**:
- A **Hub** is the top-level container — manages shared resources across projects
- A **Project** is scoped to a solution — teams work in projects, not hubs
- You deploy models at the **project** level
- Connections are defined at hub level but accessible from projects

### Prompt Flow

| Component | Description |
|-----------|-------------|
| Flow | A directed graph of processing steps |
| Node | A single step (LLM call, Python function, data transform) |
| Connection | Linked AI service (OpenAI, AI Search, etc.) |
| Evaluation flow | Measures output quality with metrics |

**Prompt Flow use cases on exam**:
- Build RAG pipelines visually
- Evaluate model outputs (groundedness, coherence, fluency)
- A/B test prompt variants
- Export flows as REST endpoints

### RAG Pattern — Retrieval-Augmented Generation

This is the most important architecture pattern in Domain 2.

```
User Query
    ↓
1. Generate embedding (Azure OpenAI text-embedding model)
    ↓
2. Vector search in Azure AI Search (finds relevant chunks)
    ↓
3. Retrieve top-K document chunks
    ↓
4. Construct augmented prompt:
   "Answer using ONLY this context: {chunks}\nQuestion: {query}"
    ↓
5. Azure OpenAI generates grounded response
    ↓
Response to User
```

**Why RAG over fine-tuning?**

| Factor | RAG | Fine-tuning |
|--------|-----|-------------|
| Cost | Lower (no retraining) | High (GPU compute) |
| Dynamic data | ✅ Real-time | ❌ Snapshot in time |
| Hallucination control | ✅ Grounded in context | Partial |
| Data freshness | ✅ Always current | ❌ Requires retraining |
| Use case | Knowledge base Q&A | Domain-specific style/tone |

**Exam rule**: "Ground model in company documents without hallucination" = **RAG**

### Model Evaluation Metrics

| Metric | Measures | Range |
|--------|----------|-------|
| Groundedness | Are answers supported by context? | 1–5 |
| Coherence | Is the response logically structured? | 1–5 |
| Fluency | Is the language natural and grammatical? | 1–5 |
| Relevance | Does the answer address the question? | 1–5 |
| Similarity | How close to a reference answer? | 0–1 (cosine) |

---

## 2.2 Use Azure OpenAI in Foundry Models

### Available Models (Know These)

| Model | Use Case | Key Fact |
|-------|---------|---------|
| GPT-4o | Chat, reasoning, vision | Multimodal — accepts text + images |
| GPT-4o mini | Cost-efficient chat | Smaller, faster, cheaper than GPT-4o |
| GPT-4 Turbo | Long context reasoning | 128K context window |
| DALL-E 3 | Image generation | Only n=1 per request |
| Whisper | Speech-to-text | Audio transcription |
| text-embedding-ada-002 | Vector embeddings | 1536 dimensions |
| text-embedding-3-small | Newer embeddings | Cost-efficient, 1536 dim |

### Deployment Types

| Type | Description | When to Use |
|------|-------------|-------------|
| Standard | Pay-per-call, shared | Variable traffic, testing |
| Provisioned Throughput (PTU) | Reserved capacity | Predictable high-volume traffic |
| Global Standard | Routes globally for best availability | High availability |
| Global Provisioned | PTU with global routing | High volume + availability |

**Exam rule**: "Guarantee response time / consistent latency" = **Provisioned Throughput**

### Chat Completions API

```python
response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user",   "content": "Explain RAG in one sentence."},
        {"role": "assistant", "content": "..."},   # previous response (multi-turn)
        {"role": "user",   "content": "Give an example."}
    ],
    temperature=0.7,
    max_tokens=500,
    top_p=1.0,
    frequency_penalty=0.0,
    presence_penalty=0.0
)
```

### Key Parameters (Exam Favourite)

| Parameter | Range | Effect | Exam Hint |
|-----------|-------|--------|-----------|
| `temperature` | 0–2 | Creativity / randomness | 0 = deterministic (facts), 1–2 = creative |
| `max_tokens` | 1–model max | Response length limit | Limits output, not input |
| `top_p` | 0–1 | Nucleus sampling | Use instead of temperature, not both |
| `frequency_penalty` | -2 to 2 | Penalize repeated tokens | Reduces repetition |
| `presence_penalty` | -2 to 2 | Penalize tokens already used | Encourages new topics |
| `stop` | string/array | Stop sequence | Stops generation at pattern |
| `n` | integer | Number of completions | DALL-E 3 only allows n=1 |

### DALL-E Image Generation

```python
response = client.images.generate(
    model="dall-e-3",
    prompt="An abstract blue and white Azure logo",
    size="1024x1024",   # Options: 1024x1024, 1792x1024, 1024x1792
    quality="standard", # "standard" or "hd"
    n=1                 # DALL-E 3 only supports n=1
)
image_url = response.data[0].url
```

**Exam gotcha**: DALL-E 3 only supports `n=1`. DALL-E 2 supports `n` > 1.

### Multimodal (Vision) Input

```python
response = client.chat.completions.create(
    model="gpt-4o",  # Must be a vision-capable model
    messages=[{
        "role": "user",
        "content": [
            {"type": "text", "text": "What is in this image?"},
            {"type": "image_url", "image_url": {"url": "https://example.com/image.jpg"}}
        ]
    }]
)
```

---

## 2.3 Optimize and Operationalize a Generative AI Solution

### Prompt Engineering Techniques

| Technique | Description | When to Use |
|-----------|-------------|-------------|
| Zero-shot | No examples, just instruction | Simple tasks, general LLMs |
| Few-shot | Include examples in prompt | Complex formats, specific outputs |
| Chain-of-thought | Ask model to "think step by step" | Math, reasoning, multi-step |
| System prompts | Set persona/instructions | All production apps |
| Prompt templates | Variables in reusable prompts | Foundry Prompt Flow |

**Exam rule**: Model gives wrong format → few-shot prompting (add examples)

### Fine-tuning vs. RAG vs. Prompt Engineering

| Approach | Cost | Data | Best For |
|----------|------|------|---------|
| Prompt engineering | Free | None | Improving response style/format |
| RAG | Low | External corpus | Grounding in dynamic knowledge |
| Fine-tuning | High | Labeled examples | Domain-specific style, consistent tone |

**Exam rule**: "Improve accuracy with new knowledge" = RAG not fine-tuning

### Monitoring and Tracing

- **Azure Monitor** — Track token usage, latency, request count
- **Tracing** in Foundry — Captures inputs/outputs of each flow node
- **Feedback collection** — Thumbs up/down signals collected, used for evaluation
- **Reflection** — Agent evaluates its own output and retries if quality is low

### Container Deployment for Generative AI

- Deploy models in containers for **edge/offline** scenarios
- Requires: billing endpoint, Eula=accept
- Supports: some Azure OpenAI models via ONNX runtime

---

## Practice Questions — Domain 2

**Q1**: A company wants their customer service chatbot to answer questions using 50,000 internal policy documents. The documents are updated weekly. They want to minimize hallucination. What should you implement?

A) Fine-tune GPT-4o on all 50,000 documents
B) Use RAG: index documents in Azure AI Search and ground OpenAI responses with retrieved context
C) Set temperature=0 on the GPT-4o deployment
D) Use Custom Question Answering with all documents imported

**Answer: B** — RAG provides dynamic grounding with current documents. Fine-tuning (A) is a snapshot and expensive. Temperature=0 (C) reduces randomness but doesn't reduce hallucination from the model's training. Custom QA (D) doesn't scale well to 50K docs.

---

**Q2**: A development team is building a legal document assistant. They need consistent, deterministic responses — the same question must always get the same answer. Which parameter configuration achieves this?

A) temperature=1.0, top_p=0.9
B) temperature=0, top_p=1.0
C) temperature=2.0, frequency_penalty=1.0
D) temperature=0.5, presence_penalty=0.5

**Answer: B** — temperature=0 makes the model deterministic (always picks highest-probability token). top_p=1.0 means no nucleus sampling restriction.

---

**Q3**: You are evaluating outputs from a RAG-based chatbot. Users report the answers are well-written but sometimes don't match the retrieved source documents. Which evaluation metric should you prioritize improving?

A) Fluency
B) Coherence
C) Groundedness
D) Relevance

**Answer: C** — Groundedness measures whether the response is supported by the provided context/sources. High fluency + low groundedness = well-written but hallucinated answers.

---

## Related Documentation

- [Azure OpenAI documentation](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [RAG with Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/use-your-data-quickstart)
- [Microsoft Foundry Prompt Flow](https://learn.microsoft.com/en-us/azure/ai-studio/how-to/flow-develop)
- [Azure OpenAI model evaluation](https://learn.microsoft.com/en-us/azure/ai-studio/how-to/evaluate-generative-ai-app)
- [Fine-tuning Azure OpenAI models](https://learn.microsoft.com/en-us/azure/ai-services/openai/how-to/fine-tuning)
