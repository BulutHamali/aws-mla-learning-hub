# ML Engineering Decision Guide

Start with the requirement, not the product name. These matrices are recall aids; validate implementation details in current AWS documentation and the linked topic guides.

## Data ingestion and preparation

| Requirement | Strong first candidate | Why |
|---|---|---|
| Stream into S3/Redshift/OpenSearch, no code | Data Firehose | Managed delivery, format conversion, buffering |
| Ordered stream, replay, many consumers | Kinesis Data Streams | Retention and independent consumers |
| Stateful real-time aggregation | Managed Service for Apache Flink | Windows and state on streams |
| Existing Kafka | Amazon MSK | Kafka compatibility |
| No-code cleaning and profiling | Glue DataBrew | Visual recipes, profile jobs |
| ML data prep that becomes a pipeline step | SageMaker Data Wrangler | Exports to Pipelines, Feature Store, Processing |
| Serverless Spark ETL across sources | AWS Glue | Managed Spark, Data Catalog |
| Custom large-scale Spark/Hadoop | Amazon EMR | Cluster control |
| Ad hoc SQL over S3 | Athena | Serverless queries |
| Same features for training and inference | SageMaker Feature Store | Online + offline stores |

Ask next: who builds it (code or no code), how fresh must data be, and must it be replayed? See [guides 02–06](../topic-guides/00-README.md#1-data-preparation-for-ml-and-ai).

## Feeding data to training

| Requirement | Strong first candidate | Watch for |
|---|---|---|
| Small dataset, simplest | File mode | Full copy before training starts |
| Large dataset, start fast, file-based code | FastFile mode | Sequential read patterns work best |
| Built-in algorithm streaming RecordIO | Pipe mode | Code must read a stream |
| Max throughput, many epochs/instances | FSx for Lustre | Extra service cost |
| Shared files across jobs and notebooks | EFS | Throughput mode |

## Data quality, bias, and privacy

| Requirement | Strong first candidate |
|---|---|
| Rule-based quality checks inside ETL | Glue Data Quality |
| Human labels | SageMaker Ground Truth (automated labeling to cut cost) |
| Bias in data before training | Clarify pre-training metrics (CI, DPL) |
| Rare positive class | Resampling / SMOTE / class weights |
| Find PII stored in S3 | Macie |
| Remove PII from text | Comprehend PII detection / Glue Detect PII |
| Block or mask PII in FM conversations | Bedrock Guardrails sensitive information filters |

## Modeling approach

| Requirement | Strong first candidate | Watch for |
|---|---|---|
| Common vision/text/speech task, least effort | AWS AI service | Custom versions exist (Custom Labels, custom classification) |
| Generate or summarize text, no training | Bedrock FM + prompt engineering | Token cost, model access |
| Answers from private, changing documents | Bedrock Knowledge Bases (RAG) | Chunking and retrieval quality |
| Consistent format/tone the prompt can't achieve | Fine-tuning | Catastrophic forgetting, data quality |
| Domain vocabulary from unlabeled corpus | Continued pre-training | Large data volume |
| Smaller, cheaper model with similar task quality | Distillation | Evaluate on your data |
| Open-weight model under your control | SageMaker JumpStart | You manage endpoint capacity |
| Tabular prediction | XGBoost / AutoGluon / Canvas | Feature engineering still matters |
| Must explain each decision | Interpretable model or Clarify SHAP | Regulators may require documentation |

## Training efficiency

| Symptom or goal | Strong first candidate |
|---|---|
| Existing script in a supported framework | Script mode |
| Unsupported framework | BYOC in ECR |
| Cut training cost, interruptible | Managed Spot Training + checkpoints |
| Model too large for one GPU | Model parallel / sharded data parallel |
| Huge dataset, model fits | Data parallel |
| Many short experiments, slow startup | Warm pools |
| Overfitting | Regularization, early stopping, more data |
| Diverging loss | Lower learning rate, gradient clipping |
| Tune with fewest jobs | AMT Bayesian |
| Tune neural nets fast | AMT Hyperband |

## Inference

| Requirement | Strong first candidate | Watch for |
|---|---|---|
| Low latency, steady traffic | Real-time endpoint | Idle cost |
| Intermittent traffic, small payloads | Serverless Inference | No GPU, cold starts, no Model Monitor/VPC |
| Large payloads or long processing | Asynchronous inference | Results in S3, SNS notification |
| Score a dataset offline | Batch transform | No persistent endpoint |
| Many similar models, sparse traffic | Multi-model endpoint | Same framework, load latency |
| Multiple FMs sharing GPUs | Inference components | Per-model resource settings |
| Serial preprocessing → model | Inference pipeline | Up to 15 containers |
| FM as an API | Amazon Bedrock | Quotas, Provisioned Throughput |
| External weights through Bedrock | Custom Model Import | Supported architectures |
| Edge devices | SageMaker Neo | Target hardware |

## Releasing and testing models

| Requirement | Strong first candidate |
|---|---|
| Validate on live traffic with zero user impact | Shadow testing |
| Compare business KPIs between models | A/B production variants |
| Gradual rollout with automatic rollback | Blue/green canary or linear + CloudWatch alarms |
| Human approval before deploy | Model Registry approval / CodePipeline manual approval |
| Retrain on drift | Model Monitor → CloudWatch alarm → EventBridge → SageMaker Pipelines |
| Retrain on schedule | EventBridge Scheduler → SageMaker Pipelines |
| Existing Airflow orchestration | Amazon MWAA |
| Roll back an agent | Agent alias → previous version |

## Monitoring, audit, and compliance

| Question asks… | Strong first candidate |
|---|---|
| "Has the input data changed?" | Model Monitor data quality |
| "Has accuracy dropped?" | Model Monitor model quality (with ground truth) |
| "Has fairness changed?" | Clarify bias drift |
| "Has feature importance shifted?" | Clarify feature attribution drift |
| "What did the user ask the FM and what did it say?" | Bedrock model invocation logging |
| "Who called this API?" | CloudTrail |
| "Is this resource configured compliantly?" | AWS Config |
| "Why did the agent's tool call fail?" | AgentCore Observability / CloudWatch GenAI observability |
| "Where is latency introduced across services?" | X-Ray |

## Cost

| Requirement | Strong first candidate |
|---|---|
| Choose endpoint instance by load test | Inference Recommender |
| Cheap high-throughput DL inference | Inferentia2 instances |
| Cheap DL training | Trainium or Managed Spot Training |
| Commit to steady SageMaker AI usage | SageMaker Savings Plans |
| Spend by team or model | Cost allocation tags + Cost Explorer |
| Spending alerts | AWS Budgets |
| Lower FM token cost | Smaller model, shorter prompts, prompt caching, batch inference |

## The tie-breaker sequence

When two choices still look plausible, apply requirements in this order:

1. Eliminate anything that breaks a hard constraint: payload size, timeout, GPU need, latency, data residency, network isolation, or label availability.
2. Prefer the option that satisfies quality, safety, and compliance requirements explicitly.
3. Apply the question's optimization phrase: lowest cost, least operational overhead, lowest latency, or fastest implementation.
4. Reject designs that add unrequested custom code, manual steps, or long-lived credentials.
