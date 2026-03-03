# Contributing to AI-102 Cert Prep

Contributions are welcome! Help improve study materials, fix errors, or add practice questions.

## What to Contribute

- **Corrections**: If a fact is outdated or incorrect (exam objectives change!)
- **New practice questions**: Follow the scenario-based format in existing domain docs
- **Better explanations**: Clearer descriptions of confusing concepts
- **Code examples**: Additional SDK patterns not yet covered
- **New flashcard sets**: Additional topics in `.github/prompts/flashcard-generator.md`

## How to Contribute

1. **Fork** the repository
2. **Create a branch**: `git checkout -b fix/domain-2-rag-explanation`
3. **Make changes** following the style below
4. **Test**: Run demo scripts to verify code examples work
5. **Submit a PR** with a clear description of what changed and why

## Style Guidelines

### Study Guide Docs (`docs/domain-XX-*.md`)

- Keep explanations concise — exam candidates need density, not prose
- Use tables for comparisons and decision rules
- Mark exam-specific rules clearly with `[EXAM RULE]` or `[EXAM GOTCHA]`
- Include 2–3 practice questions per domain doc
- Link to official Microsoft Learn documentation

### Practice Questions

Each question must:
- Present a realistic 2–4 sentence business scenario
- Have exactly 4 options (A, B, C, D)
- Have one unambiguously correct answer
- Include explanation for why each answer is right/wrong

### Code Demos

- All demos must run in simulation mode without Azure credentials
- Use `SIMULATION_MODE = not os.environ.get("ENDPOINT_VAR")` pattern
- Add exam-relevant comments explaining WHY the code is structured this way
- Always use `DefaultAzureCredential()` — never API keys in code

## Reporting Issues

- Outdated exam objectives → create an Issue with the official source
- Incorrect answer in mock exam → create an Issue with the correction and rationale
- Broken code → create an Issue with the error message and Python/SDK version

## Code of Conduct

Be respectful. Everyone is here to learn.
