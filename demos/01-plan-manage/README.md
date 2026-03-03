# Demo: Domain 1 — Plan and Manage Azure AI Solutions

## What This Demo Covers

- Authenticating with Managed Identity (no API keys stored)
- Calling Azure AI Language service (sentiment, NER, PII detection)
- Calling Azure AI Content Safety (content moderation)

## Running Without Azure (Simulation Mode)

The demo script automatically runs in **simulation mode** if environment variables are not set. You will see expected outputs without needing an Azure subscription.

```bash
# Simulation mode (no Azure account needed)
python demo_plan_manage.py
```

## Running With Azure (Real Mode)

Set environment variables, then run:

```bash
export LANGUAGE_ENDPOINT="https://your-service.cognitiveservices.azure.com"
export CONTENT_SAFETY_ENDPOINT="https://your-safety.cognitiveservices.azure.com"

pip install azure-ai-textanalytics azure-ai-contentsafety azure-identity
python demo_plan_manage.py
```

## Key Exam Concepts Demonstrated

| Concept | What to Notice in Code |
|---------|----------------------|
| `DefaultAzureCredential()` | Works with Managed Identity in production + `az login` locally |
| `analyze_sentiment(..., show_opinion_mining=True)` | Opinion mining is a parameter, not a separate call |
| `recognize_pii_entities()` | Returns both entities AND `redacted_text` |
| Content Safety severity levels | 0=Safe, 2=Low, 4=Medium, 6=High |

## Authentication Hierarchy (Exam Important)

```
DefaultAzureCredential tries these IN ORDER:
1. Environment variables (AZURE_CLIENT_ID, AZURE_TENANT_ID, AZURE_CLIENT_SECRET)
2. Workload Identity (CI/CD pipelines)
3. Managed Identity (production Azure resources)
4. Azure CLI (az login — local development)
5. Visual Studio / VS Code credential
6. Interactive browser
```

**Exam rule**: In production on Azure → Managed Identity (step 3) is used automatically.
No API keys needed. No code changes between environments.
