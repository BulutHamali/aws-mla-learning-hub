# Six-Week Learning Plan

This plan assumes basic AWS knowledge (IAM, S3, VPC) and some ML exposure, with 60–90 minutes on weekdays plus a longer weekend session. If you are new to ML, add a week at the start for [Start here](../START-HERE.md) and [guide 01](../topic-guides/01-ML-Foundations.md). There is no guaranteed completion time. Take the [diagnostic](../practice/diagnostic.md), then shift time toward your weak [exam domains](../EXAM-MAP.md).

## The daily loop

1. **Learn (30–40 min):** read the assigned guide and draw one diagram or table.
2. **Recall (10 min):** close the guide and write five facts or decisions from memory.
3. **Apply (15–25 min):** answer scenario questions and explain why each distractor fails.
4. **Review (5 min):** add every uncertainty to the [weak-area log](../CHECKLIST.md#weak-area-log).

## Week 1: Data foundations (Domain 1, part 1)

| Day | Focus | Output |
|---|---|---|
| 1 | [ML foundations](../topic-guides/01-ML-Foundations.md) | Overfitting vs underfitting table with three fixes each |
| 2 | [Storage and formats](../topic-guides/02-Data-Storage-Formats.md) | Decision tree: File vs FastFile vs Pipe vs FSx for Lustre |
| 3 | [Ingestion and streaming](../topic-guides/03-Ingestion-Streaming.md) | Kinesis Data Streams vs Firehose vs Flink vs MSK comparison |
| 4 | [Transformation tools](../topic-guides/04-Transformation-Tools.md) | Tool choice for five personas (analyst, data scientist, data engineer…) |
| 5 | [Feature engineering](../topic-guides/05-Feature-Engineering.md) | Pick the transform for ten example columns |
| 6 | [Feature Store](../topic-guides/06-Feature-Store.md) | Diagram online vs offline store with a point-in-time join |
| 7 | Review | Re-answer misses without notes; [workshop 1](../labs/README.md#workshop-1-fix-the-data-before-the-model) |

## Week 2: Data quality, privacy, and RAG data (Domain 1, part 2)

| Day | Focus | Output |
|---|---|---|
| 8 | [Data quality, labeling, and bias](../topic-guides/07-Data-Quality-Labeling-Bias.md) | Class imbalance fixes ranked by when to use them |
| 9 | [Sensitive data](../topic-guides/08-Sensitive-Data.md) | Macie vs Comprehend vs Guardrails: who finds or masks what |
| 10–11 | [Embeddings and RAG data](../topic-guides/09-Embeddings-RAG-Data.md) | Chunking strategy and vector store choice for three document sets |
| 12 | Diagnostic questions 1–3 | Log every miss with a decision rule |
| 13 | [Decision guide: data](../decision-guides/README.md#data-ingestion-and-preparation) | Explain each row aloud |
| 14 | Review | Domain 1 recap from memory; spaced re-check of week 1 misses |

## Week 3: Classic model development (Domain 2, part 1)

| Day | Focus | Output |
|---|---|---|
| 15 | [Choosing a modeling approach](../topic-guides/10-Choosing-Modeling-Approach.md) | The build-vs-buy ladder from memory |
| 16 | [AWS AI services](../topic-guides/11-AWS-AI-Services.md) | Input → service → output table |
| 17 | [Built-in algorithms](../topic-guides/12-SageMaker-Built-in-Algorithms.md) | Problem → algorithm flashcards |
| 18 | [SageMaker AI training](../topic-guides/13-SageMaker-Training.md) | Script mode vs BYOC; Spot + checkpoint sketch |
| 19 | [Hyperparameters and tuning](../topic-guides/14-Hyperparameters-Tuning.md) | Symptom → knob table; AMT strategy comparison |
| 20 | [Evaluation metrics](../topic-guides/15-Evaluation-Metrics.md) | Write precision/recall/F1 formulas and pick metrics for five scenarios |
| 21 | Review | [Workshop 2](../labs/README.md#workshop-2-choose-the-metric-the-business-actually-needs); diagnostic 4–5 |

## Week 4: Foundation models and evaluation (Domain 2, part 2)

| Day | Focus | Output |
|---|---|---|
| 22–23 | [Bedrock and foundation models](../topic-guides/16-Bedrock-Foundation-Models.md) | Prompting vs RAG vs fine-tuning vs distillation decision table |
| 24 | [GenAI evaluation](../topic-guides/17-GenAI-Evaluation.md) | Metric for translation, summary, chatbot, RAG retrieval |
| 25 | [Experiments, explainability, registry](../topic-guides/18-Experiments-Explainability-Registry.md) | MLflow → Model Registry → approval flow diagram |
| 26 | [RAG and agents in production](../topic-guides/23-RAG-Agents-Production.md) | Knowledge base and agent architecture with versioning |
| 27 | [Scenario challenges](../practice/scenario-challenges.md) 1–4 | Score each with the three-point rubric |
| 28 | Review | Domain 2 recap; diagnostic 6 |

## Week 5: Deployment and MLOps (Domain 3)

| Day | Focus | Output |
|---|---|---|
| 29–30 | [Inference options](../topic-guides/19-Inference-Options.md) | Payload/duration/traffic/GPU decision tree |
| 31 | [Deployment strategies and scaling](../topic-guides/20-Deployment-Strategies-Scaling.md) | Canary vs linear vs shadow vs A/B table |
| 32 | [Containers, IaC, VPC](../topic-guides/21-Containers-IaC-VPC.md) | Private training job network diagram with endpoints |
| 33–34 | [MLOps and CI/CD](../topic-guides/22-MLOps-CICD.md) | Two-pipeline MLOps diagram with triggers |
| 35 | Review | [Workshop 3](../labs/README.md#workshop-3-pick-the-endpoint-from-four-facts); diagnostic 7–8 |

## Week 6: Operate, secure, and final review (Domain 4)

| Day | Focus | Output |
|---|---|---|
| 36 | [Model monitoring](../topic-guides/24-Model-Monitoring.md) | Four Model Monitor types: baseline, labels needed?, action |
| 37 | [Cost and performance](../topic-guides/25-Cost-Performance.md) | Ten cost levers ranked by impact for one workload |
| 38 | [Security](../topic-guides/26-Security.md) | Role-by-role permission map of an ML system |
| 39 | [Responsible AI and guardrails](../topic-guides/27-Responsible-AI-Guardrails.md) | Guardrail policy per requirement; [workshop 4](../labs/README.md#workshop-4-secure-and-monitor-a-rag-assistant) |
| 40 | Full timed practice exam (independent source) | Log misses by concept |
| 41 | Repair day | Revisit every logged miss; re-explain the rule |
| 42 | [Exam traps](../topic-guides/28-Exam-Traps-KeyPatterns.md) + pocket cards | Light review only; rest |

## Spaced review

Recheck each weak-area entry after 2 days, 7 days, and before the exam. Mark it fixed only if you can solve a *new* scenario on that concept, not the same question again.
