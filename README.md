# AWS ML Engineer Associate Learning Hub

A practical, plain-language path to the **AWS Certified Machine Learning Engineer – Associate** exam (MLA-C02, with notes for anyone still holding an MLA-C01 booking).

This repository combines 28 concise topic guides with a repeatable learning system: choose a study path, learn the service trade-offs, solve ML engineering scenarios, track weak areas, and verify details against AWS documentation.

> [!IMPORTANT]
> This is an independent community resource, not an exam dump, and not affiliated with or endorsed by AWS. The exam changes. MLA-C02 entered beta in late September 2026 and is the English exam going forward; MLA-C01 English delivery ended on 2026-09-28. Use the [official exam page](https://aws.amazon.com/certification/certified-machine-learning-engineer-associate/) and the [MLA-C02 exam guide](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02.html) as the final authority.

## Choose your path

| If you have… | Start here | Suggested rhythm |
|---|---|---|
| 6–8 weeks | [Six-week learning plan](learning-paths/6-week-plan.md) | Learn → recall → scenario → review |
| 2–3 weeks | [Topic index](topic-guides/00-README.md) | Prioritize data prep, SageMaker training/inference, Bedrock, and monitoring |
| The last six days | [Six-day final review](learning-paths/6-day-final-review.md) | GenAI layer, data prep, timed practice, then exam traps |
| A few days | [Decision guide](decision-guides/README.md) | Practice the service choices you are most likely to confuse |
| An exam booked | [Progress tracker](CHECKLIST.md) | Turn every missed question into a named weak area |

New to ML or to AWS? Start with the [prerequisites and glossary](START-HERE.md). Check the [exam-domain map](EXAM-MAP.md) and take the [diagnostic](practice/diagnostic.md) to choose weak areas.

Then test your reasoning with the [scenario challenges](practice/scenario-challenges.md). The answers explain why the tempting alternatives fail, not just which option wins.

## The exam at a glance (MLA-C02)

| Domain | Weight | Guides |
|---|---|---|
| 1. Data Preparation for ML and AI | 28% | [01–09](topic-guides/00-README.md#1-data-preparation-for-ml-and-ai) |
| 2. ML Model and Foundation Model Development | 24% | [10–18](topic-guides/00-README.md#2-model-and-foundation-model-development) |
| 3. Deployment and Orchestration of ML and AI Workflows | 24% | [19–23](topic-guides/00-README.md#3-deployment-and-orchestration) |
| 4. Operating, Monitoring, and Securing ML and AI Solutions | 24% | [24–27](topic-guides/00-README.md#4-operating-monitoring-and-securing) |

Scored as pass/fail on a 100–1,000 scale with 720 to pass. 50 scored and 15 unscored questions on the standard exam; the beta is longer (85 questions, 170 minutes) because it carries extra evaluation items. Details and sources are in the [exam map](EXAM-MAP.md).

## How to learn with this repository

1. **Understand:** read one topic guide without trying to memorize every limit.
2. **Recall:** close it and explain the service in your own words.
3. **Decide:** use the decision guide to compare similar services.
4. **Apply:** solve a scenario challenge before opening its answer.
5. **Repair:** record misses in the progress tracker and revisit them after 48 hours.
6. **Verify:** check volatile facts, quotas, and pricing in current AWS documentation.

## What is included

- [28 topic guides](topic-guides/00-README.md) with analogies, core concepts, traps, question patterns, and pocket cards
- [A six-week plan](learning-paths/6-week-plan.md) organized around active recall and spaced review
- [Decision matrices](decision-guides/README.md) for commonly confused services and techniques
- [A diagnostic](practice/diagnostic.md) and [scenario challenges](practice/scenario-challenges.md) with expandable explanations
- [A printable progress tracker](CHECKLIST.md) for topics, practice, and weak-area review
- [Design workshops](labs/README.md) with expected results; no AWS account required
- [An audit record](AUDIT.md) separating checked facts from material that still needs review
- Automated checks for internal links, heading anchors, and study-plan coverage

## What changed from MLA-C01 to MLA-C02

The four-domain structure stayed, but every domain now includes generative AI work: Amazon Bedrock foundation models, Retrieval Augmented Generation (RAG), embeddings and vector stores, agents (including Amazon Bedrock AgentCore), prompt management, GenAI evaluation, and guardrails. Domain weights shifted slightly (Domain 2 moved from 26% to 24%, Domain 3 from 22% to 24%). Classic SageMaker AI material is still the backbone. See the [exam map](EXAM-MAP.md#mla-c01-vs-mla-c02) for the comparison.

## A healthy way to use exam material

These guides teach engineering judgment rather than recalled exam questions. Do not add confidential exam content, copied practice-test questions, or claims that a question is "from the real exam." Good contributions explain a durable concept, cite an authoritative source, and make a trade-off easier to understand.

## Accuracy and contributions

AWS ML services change fast, and some services have been renamed or retired recently (for example, SageMaker became SageMaker AI). If you find an outdated limit, ambiguous explanation, or missing trade-off, open a fact-check issue or submit a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md) for the evidence and writing standards.

## License

Created by [Bulut Hamali](https://github.com/BulutHamali). Structure and learning approach follow the companion [AWS SAA-C03 Learning Hub](https://github.com/BulutHamali/aws-saa-c03-learning-hub). Licensed under [CC BY 4.0](LICENSE). When reusing it, keep attribution and indicate your changes.
