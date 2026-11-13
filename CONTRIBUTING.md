# Contributing

Thank you for helping learners make better ML engineering decisions.

## What makes a useful contribution

- Correct an outdated or ambiguous statement and link to authoritative AWS documentation.
- Add a clear decision rule, diagram, or original scenario.
- Improve accessibility, navigation, or plain-language explanations.
- Report a broken link or a statement that needs verification.

Do not submit exam dumps, recalled live questions, copied commercial practice questions, secrets, account identifiers, or claims of guaranteed exam coverage.

## Fact-check standard

For factual changes, include:

1. The exact claim being changed.
2. A link to current AWS documentation, an AWS FAQ, or the official exam guide.
3. The date you checked it.
4. Whether the fact is regional, quota-dependent, model-dependent, configurable, or pricing-sensitive.

Prefer durable selection criteria over hard-coded limits. When a number is essential, say whether it is a default, an adjustable quota, or a hard limit. GenAI features change fast: note the check date next to any Bedrock or AgentCore detail.

## Writing style

- Lead with the learner's requirement and trade-off.
- Expand acronyms on first use.
- Explain why a tempting alternative fails.
- Keep each topic guide in the same shape: The idea, Core concepts, Question patterns, Pocket card, Self-check, sources.
- Use original scenarios; do not imitate proprietary question wording.

## Before opening a pull request

```bash
python3 scripts/check_repository.py
python3 -m unittest discover -s scripts -p 'test_*.py'
```

New topic guides must be linked from the [topic index](topic-guides/00-README.md) and the [study plan](learning-paths/6-week-plan.md); the checker fails otherwise.
