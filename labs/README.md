# Design Workshops

[Home](../README.md) · [Study plan](../learning-paths/6-week-plan.md)

These are design and failure-analysis exercises. You need paper or a text editor, 20–30 minutes per workshop, and the linked guides. No AWS account, deployment, or paid service is required. They complement, rather than replace, hands-on AWS experience.

## Workshop 1: fix the data before the model

**Goal:** diagnose data problems that look like model problems. Read [feature engineering](../topic-guides/05-Feature-Engineering.md) and [data quality](../topic-guides/07-Data-Quality-Labeling-Bias.md).

A loan default model has these columns: `income` (dollars, heavily right-skewed, 4% missing), `state` (50 values), `employment_type` (salaried, self-employed, unemployed), `loan_purpose` (12,000 free-text values), `application_date`, and `defaulted` (label, 2% positive). Validation AUC is 0.99; production AUC is 0.61. The scaler was fit on the whole dataset before the split, and a `collections_flag` column is set when an account goes to collections.

1. List each column and the transform you would apply.
2. Identify every source of leakage.
3. Decide how to split the data and when to resample.
4. Choose the evaluation metric and explain why accuracy is wrong.
5. Name the AWS tool you'd use for each step if the team is (a) analysts with no code, (b) data scientists in SageMaker Studio.

<details>
<summary>Expected result and debugging checks</summary>

- `income`: median imputation plus missing flag, log transform, then standardize (fit on training data only).
- `state`: one-hot (50 values is manageable) or target encoding with cross-folds.
- `employment_type`: one-hot (nominal).
- `loan_purpose`: too many free-text values for one-hot; clean and group, or use text embeddings / TF-IDF.
- `application_date`: split into month and day of week; use it for a **time-based split** (train on older applications, test on newer).
- Leakage: `collections_flag` is known only after default, so drop it; scaler fit on all data, so refit on training only.
- Resample or class-weight **after** splitting, training set only. Use **PR AUC, recall, or F1**: 2% positives make accuracy meaningless.
- Tools: (a) Glue DataBrew recipes and profile jobs; (b) Data Wrangler with its Data Quality and Insights report, exported to a pipeline.

</details>

**Pass:** explain why the 0.99 validation AUC was the first warning sign.

## Workshop 2: choose the metric the business actually needs

**Goal:** turn business costs into a metric and a threshold. Read [evaluation metrics](../topic-guides/15-Evaluation-Metrics.md).

A model flags insurance claims for manual review. Each reviewed claim costs $40 of staff time. Each missed fraudulent claim costs $9,000 on average. On 10,000 test claims with 150 fraudulent ones, two thresholds give:

| Threshold | TP | FP | FN | TN |
|---|---|---|---|---|
| 0.5 | 90 | 60 | 60 | 9,790 |
| 0.2 | 135 | 600 | 15 | 9,250 |

1. Compute precision and recall for each threshold.
2. Compute the cost of each threshold (review cost of all flagged claims + cost of missed fraud).
3. Pick a threshold and a metric to track.
4. Explain what changes if review capacity is capped at 200 claims per 10,000.

<details>
<summary>Expected result and debugging checks</summary>

- 0.5: precision 90/150 = 0.60; recall 90/150 = 0.60. Cost = 150 × $40 + 60 × $9,000 = $6,000 + $540,000 = **$546,000**.
- 0.2: precision 135/735 ≈ 0.18; recall 135/150 = 0.90. Cost = 735 × $40 + 15 × $9,000 = $29,400 + $135,000 = **$164,400**.
- Choose 0.2 and track **recall** (with cost per 10,000 claims as the business metric). Missed fraud dominates cost.
- With a 200-review cap, threshold 0.2 (735 flagged) is infeasible. Choose a threshold that flags at most 200 and maximize recall within that limit; precision at the top of the ranking now matters, so track **precision at K** or PR AUC.

</details>

**Pass:** explain why ROC AUC alone could not answer this question.

## Workshop 3: pick the endpoint from four facts

**Goal:** select inference options from payload, duration, traffic, and hardware. Read [inference options](../topic-guides/19-Inference-Options.md) and [deployment strategies](../topic-guides/20-Deployment-Strategies-Scaling.md).

For each workload, choose real-time, serverless, asynchronous, or batch transform, and name one scaling or cost setting:

1. A product-search reranker, 200 requests/second all day, p99 latency target 80 ms, GPU.
2. An HR policy classifier used about 30 times per day, 2 KB payloads, CPU model, latency of a few seconds is fine.
3. Video summarization, 700 MB files, 25 minutes per file, about 20 files per day.
4. Re-scoring 80 million customer records every month.
5. A text classifier called sporadically that requires a GPU.

<details>
<summary>Expected result and debugging checks</summary>

1. **Real-time**, target tracking on InvocationsPerInstance (or ConcurrentRequestsPerModel), load-tested with Inference Recommender; consider Inferentia2.
2. **Serverless Inference**, memory sized to the model; Provisioned Concurrency only if cold starts become a problem.
3. **Asynchronous inference**, scale to zero on ApproximateBacklogSizePerInstance, SNS notifications.
4. **Batch transform**, SplitType=Line, MaxConcurrentTransforms tuned, JoinSource to attach predictions.
5. Not serverless (no GPU). **Asynchronous with scale to zero** if callers can wait, otherwise a small **real-time** GPU endpoint, possibly sharing GPUs via inference components.

</details>

**Pass:** for workload 1, explain how you would roll out a new version with automatic rollback.

## Workshop 4: secure and monitor a RAG assistant

**Goal:** design operations and safety for a GenAI system. Read [RAG and agents](../topic-guides/23-RAG-Agents-Production.md), [monitoring](../topic-guides/24-Model-Monitoring.md), [security](../topic-guides/26-Security.md), and [guardrails](../topic-guides/27-Responsible-AI-Guardrails.md).

An HR assistant answers employee questions from policy documents in S3 using Bedrock Knowledge Bases. Requirements: employees only see documents for their country; responses must never include other employees' personal data; the assistant must refuse legal advice; every prompt and answer must be retained for audit; answers must not invent policy details; costs must be tracked per department.

1. Map each requirement to a control.
2. List the IAM roles involved and what each needs.
3. Define three CloudWatch alarms.
4. Describe how a policy document update reaches answers.

<details>
<summary>Expected result and debugging checks</summary>

- Country restriction: **metadata on chunks** and **metadata filtering** at retrieval based on the user's country (enforced server-side, not by the user).
- Personal data: **Guardrails sensitive information filter** (mask/block) plus removing PII from source documents before ingestion.
- Legal advice: **Guardrails denied topic**.
- Audit: **Bedrock model invocation logging** to S3 with lifecycle and KMS; CloudTrail for API activity.
- No invented details: **contextual grounding check**, prompt that restricts answers to context, faithfulness evaluation.
- Cost per department: **cost allocation tags** or separate application inference profiles per department, Cost Explorer, Budgets.
- Roles: app role (invoke model/RetrieveAndGenerate with the guardrail), knowledge base service role (read S3 prefix, invoke embedding model, write vector store, KMS decrypt), CI/CD role for updates.
- Alarms: InvocationThrottles, guardrail intervention spikes, latency, sync job failures, tokens per day.
- Updates: S3 change → EventBridge → start **ingestion job**; evaluate on a test set before and after major changes.

</details>

**Pass:** explain why filtering by country only in the front-end UI is not sufficient.
