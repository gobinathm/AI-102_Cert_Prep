# Quiz Generator Prompt — AI-102 Exam Preparation

## Usage

Use this prompt with GitHub Copilot (scoped to this repo) or any AI assistant to generate practice questions for the AI-102 exam.

---

## Prompt Template

```
You are an expert Azure AI Engineer exam question writer for the Microsoft AI-102 certification.
Your questions must follow the official exam objectives as of December 23, 2025.

Generate [NUMBER] multiple-choice practice questions for Domain [DOMAIN_NUMBER]: [DOMAIN_NAME].

Requirements for each question:
1. Present a realistic business scenario (2–4 sentences)
2. Ask a specific technical decision or implementation question
3. Provide exactly 4 answer options (A, B, C, D)
4. One answer must be clearly correct
5. The wrong answers must be plausible (common mistakes or similar services)
6. After all questions, provide an answer key with detailed explanations

Question difficulty levels:
- Easy: Service identification ("Which service should you use to...")
- Medium: Configuration ("How should you configure...")
- Hard: Trade-off analysis ("Your solution must minimize cost AND latency...")

Format each question as:
---
Question [N]:
[Scenario paragraph]

[Specific question?]

A) [Option]
B) [Option]
C) [Option]
D) [Option]
---

Domain options:
- Domain 1: Plan and Manage an Azure AI Solution (20-25%)
- Domain 2: Implement Generative AI Solutions (15-20%)
- Domain 3: Implement an Agentic Solution (5-10%)
- Domain 4: Implement Computer Vision Solutions (10-15%)
- Domain 5: Implement Natural Language Processing Solutions (15-20%)
- Domain 6: Implement Knowledge Mining and Information Extraction Solutions (15-20%)
```

---

## Example Usage

### Generate 5 questions for Domain 1:

```
Generate 5 multiple-choice practice questions for Domain 1: Plan and Manage an Azure AI Solution.
Focus on: Responsible AI, service selection, Managed Identity, and container deployment.
```

### Generate scenario-based questions across all domains:

```
Generate 10 mixed-domain practice questions for AI-102.
Include at least one question from each domain.
Make 3 of the questions focus on "which service should you use" scenarios.
Make 3 focus on Responsible AI requirements.
Make 2 focus on cost optimization decisions.
Make 2 focus on security/authentication patterns.
```

### Generate targeted weak-area questions:

```
I struggle with Azure AI Search. Generate 5 hard-difficulty questions on:
- Index schema design
- Skillset configuration
- Semantic search vs vector search
- Knowledge Store projections
Include detailed explanations for each answer.
```

---

## Sample Questions by Domain

### Domain 1 Sample
**Scenario**: Your organization needs to deploy an Azure AI Language service for production use. Security policy requires that no credentials be stored in application code or configuration files.

**Question**: How should you authenticate your application to the Azure AI Language service?

A) Store the API key in Azure Key Vault and retrieve it at runtime  
B) Use a system-assigned Managed Identity for the application  
C) Encode the API key in Base64 and include it in the app config  
D) Create a service principal and rotate the secret every 90 days  

**Answer**: B — Managed Identity eliminates stored credentials entirely. The application authenticates via Azure Entra ID with no keys in code.

---

### Domain 2 Sample
**Scenario**: A company has 50,000 internal policy documents. Users need to ask natural language questions and receive accurate answers grounded in those documents. Hallucination must be minimized.

**Question**: Which architecture should you implement?

A) Fine-tune a GPT-4 model on the policy documents  
B) Use a RAG pattern: index documents in Azure AI Search, ground Azure OpenAI responses with retrieved context  
C) Use Azure Custom Question Answering with all documents imported  
D) Increase the temperature parameter to 0 for deterministic responses  

**Answer**: B — RAG provides dynamic, document-grounded answers from the full corpus. Fine-tuning (A) is expensive and doesn't update with new documents. Custom QA (C) doesn't scale to 50K documents well. Temperature (D) affects creativity, not grounding.

---

*Use this prompt file with GitHub Copilot in VS Code for interactive studying.*
*Scope Copilot to this repository for best results.*
