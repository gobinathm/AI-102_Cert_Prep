# AI-102 Domain Weights and Study Allocation Guide

## Official Domain Weights (December 23, 2025)

| Domain | Weight | Study Priority | Recommended Time |
|--------|--------|---------------|-----------------|
| 1. Plan and Manage an Azure AI Solution | **20–25%** | ⭐⭐⭐⭐⭐ | Week 1 |
| 2. Implement Generative AI Solutions | **15–20%** | ⭐⭐⭐⭐⭐ | Weeks 2–3 |
| 3. Implement an Agentic Solution | **5–10%** | ⭐⭐⭐ | Week 4 (part) |
| 4. Implement Computer Vision Solutions | **10–15%** | ⭐⭐⭐⭐ | Week 4 (part) |
| 5. Implement NLP Solutions | **15–20%** | ⭐⭐⭐⭐⭐ | Weeks 5–6 |
| 6. Implement Knowledge Mining | **15–20%** | ⭐⭐⭐⭐⭐ | Week 7 |

## Approximate Question Count (100 questions total)

| Domain | Weight Range | Estimated Questions |
|--------|-------------|-------------------|
| Domain 1 | 20–25% | 20–25 questions |
| Domain 2 | 15–20% | 15–20 questions |
| Domain 3 | 5–10% | 5–10 questions |
| Domain 4 | 10–15% | 10–15 questions |
| Domain 5 | 15–20% | 15–20 questions |
| Domain 6 | 15–20% | 15–20 questions |

> Note: The actual exam format varies. Questions may be: multiple choice, case studies,
> drag-and-drop, hot area, or short answer. The above are rough estimates.

## High-Value Topics by Domain

### Domain 1 (Most questions — study deeply)
- Managed Identity vs API key authentication
- Content Safety features (filters, blocklists, Prompt Shields)
- Container deployment requirements and constraints
- Responsible AI principles (6 principles + examples)
- Azure Monitor for AI resources

### Domain 2 (Second highest combined with D5/D6)
- RAG pattern — all 4 steps
- Azure OpenAI parameters (temperature, max_tokens, top_p)
- Deployment types (Standard, PTU, Global)
- DALL-E constraints (n=1 for DALL-E 3)
- Fine-tuning vs RAG vs Prompt Engineering trade-offs
- Prompt Flow components

### Domain 3 (Small weight — quick wins available)
- Agent vs chatbot distinction
- Foundry Agent Service built-in tools
- Multi-agent orchestration (Semantic Kernel)
- HITL pattern

### Domain 4
- Azure Vision features vs Face API (don't confuse them)
- Custom Vision: Classification vs Object Detection
- Precision vs Recall interpretation
- Video Indexer vs Spatial Analysis
- OCR handles printed + handwritten in one call

### Domain 5 (Many services to know)
- CLU vs Custom Question Answering decision
- CLU entity types (ML, List, Regex, Prebuilt)
- SSML elements for TTS customization
- Custom Speech use cases
- Custom Translator use case
- CQA export format (TSV)

### Domain 6 (Technical depth required)
- AI Search pipeline components (index/indexer/skillset/data source)
- Built-in vs custom skills
- Query type selection (semantic = S1+, vector needs embeddings)
- Knowledge Store projection types (object/file/table)
- Document Intelligence: Template vs Neural vs Composed
- Content Understanding for multi-modal processing

## Score Impact Analysis

If you score 80% on the highest-weight domains (1, 2, 5, 6) and 50% on lower domains:
- D1 (22% weight, 80%): 17.6 points
- D2 (17% weight, 80%): 13.6 points
- D5 (17% weight, 80%): 13.6 points
- D6 (17% weight, 80%): 13.6 points
- D3 (7% weight, 50%): 3.5 points
- D4 (12% weight, 50%): 6.0 points
**Total: 67.9% → 679/1000 → FAIL**

**Lesson**: You cannot ignore any domain and still pass! Aim for 70%+ in all domains.
