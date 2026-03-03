# Scenario Builder Prompt — AI-102 Architecture Walkthroughs

## Purpose

Use this prompt to walk through realistic Azure AI architecture scenarios — the type that appear as multi-question case studies on the AI-102 exam.

---

## Scenario Builder Prompt

```
You are a senior Azure AI solutions architect helping a candidate prepare for the AI-102 exam.

I will describe a business problem. You will:
1. Identify which Azure AI services are needed
2. Explain the architecture step-by-step
3. Highlight responsible AI considerations
4. Point out common mistakes candidates make
5. Generate 3 exam-style questions based on this scenario

Business problem: [DESCRIBE YOUR SCENARIO]
```

---

## Predefined Scenarios to Practice

### Scenario 1 — Intelligent Document Processing
```
A legal firm receives 500 contracts per day in PDF format. They need to:
- Extract party names, dates, and financial terms from each contract
- Classify contracts by type (employment, vendor, NDA)
- Flag documents containing PII
- Make all contracts searchable by content

Walk me through the Azure AI architecture, services needed, and 3 exam questions.
```

### Scenario 2 — Customer Support Chatbot
```
A retail company wants to build a chatbot that:
- Answers product questions from a FAQ database
- Routes complex questions to human agents
- Works in English, French, and Spanish
- Handles voice input from mobile users

Walk me through the Azure AI architecture, services needed, and 3 exam questions.
```

### Scenario 3 — Content Moderation Platform
```
A social media platform needs to:
- Review user-uploaded images for prohibited content
- Detect hate speech and violence in text posts
- Prevent users from injecting harmful prompts into their AI features
- Generate a compliance report for regulators

Walk me through the Responsible AI architecture and 3 exam questions.
```

### Scenario 4 — Manufacturing Quality Control
```
A factory needs a computer vision system that:
- Inspects products on a conveyor belt for defects
- Works without internet connectivity (on-premise servers)
- Can be retrained when new defect types emerge
- Alerts operators in real-time

Walk me through the architecture using Azure AI services and 3 exam questions.
```

### Scenario 5 — Research Intelligence Platform
```
A pharmaceutical company has 200,000 research papers and clinical trial documents.
Scientists need to:
- Search documents using natural language queries
- Find semantically similar documents to a given paper
- Extract drug names, dosages, and trial outcomes automatically
- Ask questions like "what trials showed efficacy for compound X?"

Walk me through a RAG + knowledge mining architecture and 3 exam questions.
```

### Scenario 6 — Autonomous AI Agent
```
A financial services company wants to build an AI agent that:
- Monitors customer accounts for suspicious activity
- Autonomously gathers additional context from multiple systems
- Escalates to human reviewers when confidence is low
- Maintains an audit trail of all decisions

Walk me through the agentic solution architecture and 3 exam questions.
```

---

## How to Use with GitHub Copilot

1. Open this file in VS Code
2. Activate GitHub Copilot Chat
3. Type: `Using the context of this repo, walk me through Scenario 1`
4. Ask follow-up questions to go deeper on any service

---

*Best results when Copilot is scoped to the AI-102_Cert_Prep repository*
*and you have the azure-docs repository also available as context.*
