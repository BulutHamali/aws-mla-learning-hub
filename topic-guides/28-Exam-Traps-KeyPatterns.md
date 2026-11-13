# Section 28: Exam Traps & Key Patterns

Read this last, and again on exam morning. Each line is a pattern that shows up across many scenarios. If you can explain *why* each answer wins, you are ready.

## Exam technique

1. **Find the constraint words first**: "least operational overhead," "most cost-effective," "lowest latency," "without managing infrastructure," "minimal code changes," "real time," "no internet."
2. **Eliminate answers that break one hard requirement** (wrong payload size, needs GPU on serverless, no labels for a supervised method).
3. **Prefer managed and higher-level services** when the question rewards low effort: AI service > Bedrock > JumpStart > built-in algorithm > custom code.
4. **Watch for two-part questions**: "Which TWO actions...?" Each correct option solves part of the problem.
5. **Flag and move on**. Unanswered = wrong, and there is no guessing penalty, so answer everything.

## The greatest-hits trap list

### Data

| If you see… | Think… | Not… |
|---|---|---|
| Few columns of a huge table, Athena cost | Parquet + partitioning | Bigger Athena workgroup |
| Stream to S3 with no code | Data Firehose | Kinesis Data Streams alone |
| Replay, multiple consumers | Kinesis Data Streams | Firehose, SQS |
| Analysts, no code, clean data | Glue DataBrew | Glue ETL jobs, EMR |
| Data scientists prep → pipeline | Data Wrangler → Pipelines | Manual notebooks |
| Training waits on S3 download | FastFile / Pipe / FSx for Lustre | Bigger EBS volume |
| Same features in training and serving | Feature Store | Two separate code paths |
| Rare positive class | Resample/SMOTE/class weights + recall/F1/PR AUC | Accuracy |
| Find PII in S3 | Macie | Comprehend |
| Redact PII inside text | Comprehend PII / Guardrails | Macie |
| Answers from changing private docs | RAG | Fine-tuning |
| Cheapest vector storage at scale | S3 Vectors | In-memory vector DB |

### Modeling

| If you see… | Think… | Not… |
|---|---|---|
| Common AI task, least effort | AI service (Textract, Rekognition, Comprehend…) | Custom model |
| Tabular, strong default | XGBoost | Deep learning |
| Many related time series | DeepAR | One model per series |
| Unusual IP per user | IP Insights | Random Cut Forest |
| Train loss low, validation high | Overfitting → regularize, early stop, more data | More epochs |
| Loss NaN / oscillates | Lower learning rate | Bigger batch alone |
| Fewest tuning jobs | Bayesian | Grid |
| Fast tuning of neural nets | Hyperband | Random |
| Interrupted Spot training restarted from zero | Checkpoints to S3 | On-Demand only |
| Existing script, supported framework | Script mode | BYOC |
| FN costly | Recall | Precision |
| FP costly | Precision | Recall |
| Explain one decision | Clarify SHAP (local) | Feature importance chart only |
| Consistent format/tone from FM | Fine-tuning (after prompting fails) | RAG |
| Translation / summary metric | BLEU / ROUGE | Accuracy |
| Open-ended answer quality at scale | LLM-as-a-judge | Exact match |

### Deployment

| If you see… | Think… | Not… |
|---|---|---|
| Steady low-latency traffic | Real-time endpoint | Serverless |
| Sporadic traffic, small payload, no GPU | Serverless Inference | Real-time 24/7 |
| Large payload, long processing, notify | Asynchronous + SNS | Real-time |
| Whole dataset, offline | Batch transform | Endpoint |
| Thousands of similar models | Multi-model endpoint | One endpoint each |
| Preprocess → predict chain | Inference pipeline | Client-side preprocessing |
| Test on live traffic, no user impact | Shadow variant | A/B test |
| Gradual rollout with auto rollback | Blue/green canary/linear + CloudWatch alarms | Manual swap |
| Train in private subnet, no NAT, S3 fails | S3 gateway endpoint | NAT gateway as only fix |
| No outbound network at all | Network isolation | Security group only |
| Retrain on drift | Model Monitor → alarm → EventBridge → Pipelines | Cron polling script |
| Approve then deploy | Model Registry approval → EventBridge | Email + manual deploy |
| External weights served via Bedrock | Custom Model Import | Rebuild model |
| Agent with own framework, serverless | AgentCore Runtime | EC2 hosting |
| Roll back an agent | Alias → previous version | Edit the draft |

### Operations and security

| If you see… | Think… | Not… |
|---|---|---|
| Accuracy decline in production | Model quality monitor + ground truth | Data quality monitor alone |
| Input distribution change | Data quality monitor + baseline | Retrain blindly |
| Monitoring on serverless endpoint | Not supported, change endpoint type | Enable data capture |
| Prompt/response audit log | Bedrock invocation logging | CloudTrail |
| Who called an API | CloudTrail | CloudWatch metrics |
| Config compliance | AWS Config | CloudTrail |
| Cheap DL inference | Inferentia2 | Bigger GPU |
| Instance choice by load test | Inference Recommender | Guessing |
| Commit to SageMaker AI usage | SageMaker Savings Plans | EC2 RIs |
| Job AccessDenied on S3 | Execution role + KMS key policy | User's console permissions |
| Image CVEs / code secrets | Inspector / CodeGuru Security | Macie |
| Hallucination vs retrieved context | Guardrails contextual grounding | Higher temperature |
| Refuse a topic | Guardrails denied topic | Prompt only |
| Production Bedrock credentials | IAM role / short-term API key | Long-term API key |

## Ten decision rules to say out loud

1. Pick the **highest-level managed service** that meets the requirement.
2. **Payload, duration, traffic, GPU** choose the inference option.
3. **The cost of each error** chooses the metric.
4. **Fresh facts → RAG; new behavior → fine-tuning; try prompts first.**
5. **Fit transforms on training data only**; split before resampling.
6. **Spot needs checkpoints.**
7. **Model quality monitoring needs labels.**
8. **Jobs act through their execution role**, and encrypted data needs the KMS key policy too.
9. **Events (EventBridge) connect stages**: drift, approval, new data.
10. **Guardrails and evaluation are part of the system**, not optional extras.

Reviewed: 2026-11-12. Each line is backed by the source links in its topic guide.
