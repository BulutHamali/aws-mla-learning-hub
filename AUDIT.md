# Accuracy and Coverage Audit

Review date: 2026-11-12. Scope: alignment with the official MLA-C02 exam guide, targeted verification of high-impact and fast-changing facts against AWS sources, and automated navigation checks.

## Verdict

This repository is original material written for the MLA-C02 blueprint, with notes for MLA-C01. It is a study companion, not a line-by-line certification of every AWS feature. Technical checks validate navigation and structure, not AWS factual truth. Read it alongside current documentation and independent practice.

## What was checked against AWS sources

| Area | Claim | Evidence |
|---|---|---|
| Exam structure | Four domains and weights (28/24/24/24), 50 scored + 15 unscored, 720 passing, compensatory scoring, question types | [MLA-C02 exam guide](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02.html) |
| Exam status | C01 English last date 2026-09-28; C02 beta from 2026-09-29, 85 questions, 170 minutes; C02 GA date TBD | [Exam page](https://aws.amazon.com/certification/certified-machine-learning-engineer-associate/) |
| Task statements | Every task (1.1–4.3) mapped in the [exam map](EXAM-MAP.md) | Domain pages [1](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain1.html), [2](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain2.html), [3](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain3.html), [4](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain4.html) |
| In-scope services | Service lists in guides follow the C02 in-scope list; retired or removed services are flagged | [In-scope services](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/mla-02-in-scope-services.html) |
| Inference limits | Real-time 25 MB / 60 s; Serverless 4 MB / 60 s; Async 1 GB / 1 hour; batch for GB-scale datasets | [Deployment options](https://docs.aws.amazon.com/sagemaker/latest/dg/deploy-model-options.html) |
| Serverless Inference | 1–6 GB memory, up to 200 concurrency per endpoint, no GPU/VPC/MME/Model Monitor/data capture | [Serverless endpoints](https://docs.aws.amazon.com/sagemaker/latest/dg/serverless-endpoints.html) |
| Bedrock API keys | Short-term up to 12 hours and recommended for production; long-term for exploration | [Bedrock API keys](https://docs.aws.amazon.com/bedrock/latest/userguide/api-keys.html) |
| S3 Vectors | Generally available (December 2025) | [What's New](https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-s3-vectors-generally-available) |
| Bedrock Agents lifecycle | Now "Agents Classic": closed to new sign-ups, maintenance mode; AWS points new agents to Strands Agents and AgentCore | [Bedrock Agents](https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html) |
| Bedrock customization | Overview lists supervised fine-tuning, reinforcement fine-tuning, distillation; continued pre-training kept as an exam concept with a caveat | [Model customization](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html) |
| Guardrails policies | Content filters, denied topics, word filters, sensitive information filters, contextual grounding, Automated Reasoning checks | [Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html) |
| Bedrock metrics | Invocations, InvocationLatency, InvocationThrottles, Input/OutputTokenCount, TimeToFirstToken, cache token counts | [Runtime metrics](https://docs.aws.amazon.com/bedrock/latest/userguide/monitoring-runtime-metrics.html) |
| Deployment guardrails | Blue/green traffic shifting modes: all at once, canary, linear; rolling is a separate option | [Deployment guardrails](https://docs.aws.amazon.com/sagemaker/latest/dg/deployment-guardrails.html) |
| AMT strategies | Grid, random, Bayesian, Hyperband | [Tuning strategies](https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-how-it-works.html) |
| Model Monitor types | Data quality, model quality, bias drift, feature attribution drift | [Model Monitor](https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor.html) |
| Source links | Every external documentation link in the topic guides was opened and its page title confirmed on 2026-11-12 | Manual check |

## Known limits and items to re-verify

| Priority | Item | Why |
|---|---|---|
| High | Exam format once C02 reaches general availability | Beta length and pricing differ from standard |
| High | Bedrock feature names and availability (customization methods, Custom Model Import architectures, prompt caching, intelligent prompt routing, Automated Reasoning checks) | Bedrock changes often and varies by Region and model |
| High | AgentCore components and naming | Recently launched service |
| Medium | Feature Store online store tiers, MLflow on SageMaker AI capabilities | Evolving features |
| Medium | Lifecycle of older AI services (Forecast, Lookout family) | Closures and retirements |
| Medium | Instance families named in [guide 25](topic-guides/25-Cost-Performance.md) | New generations launch regularly |
| Low | Built-in algorithm input formats | Stable, but check per algorithm |

## How to report a problem

Open a [fact-check issue](.github/ISSUE_TEMPLATE/fact-check.yml) with the location, the claim, an authoritative source, and the date checked. See [CONTRIBUTING.md](CONTRIBUTING.md).
