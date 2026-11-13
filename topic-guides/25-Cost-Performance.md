# Section 25: Cost & Performance Optimization

## The idea

ML bills come from three meters: **compute while training**, **compute while serving**, and for FMs, **tokens**. Training is usually a burst you can schedule and interrupt. Serving runs 24/7 and quietly dominates long-term cost. Tokens grow with every extra sentence in a prompt. Optimization means picking the right hardware, paying the right way for it, and not paying for idle time.

## Core concepts

### Instance families for ML (task 4.2.1)

| Family | Hardware | Typical use |
|---|---|---|
| **ml.m / ml.c / ml.r** | General, compute, memory-optimized CPU | Tabular models, XGBoost, preprocessing, small endpoints |
| **ml.g** (for example g5, g6) | NVIDIA GPUs, cost-effective | Inference for deep learning, small/medium training, fine-tuning |
| **ml.p** (for example p4d, p5) | High-end NVIDIA GPUs | Large-scale training, large model inference |
| **ml.inf2** | **AWS Inferentia2** | Low-cost, high-throughput deep learning and LLM **inference** |
| **ml.trn1 / trn2** | **AWS Trainium** | Cost-efficient deep learning **training** |
| **Burstable (t)** | Low baseline CPU | Notebooks, dev; not for steady production |

**Memory hook:** **Inf**erentia for **inf**erence, **Tr**ainium for **tr**aining. Both need models compiled with the **AWS Neuron SDK**.

**THE trap:** "Reduce inference cost for a deep learning model at high throughput" → **Inferentia (inf2)**. "Reduce training cost for deep learning" → **Trainium (trn)** or Managed Spot Training.

### Right-sizing tools (task 4.2.4)

| Tool | What it does |
|---|---|
| **SageMaker Inference Recommender** | Load-tests your model on candidate instance types; recommends instance type, count, and configuration with cost/latency trade-offs |
| **AWS Compute Optimizer** | Recommendations for EC2, Auto Scaling groups, Lambda, EBS, ECS on Fargate based on utilization |
| **CloudWatch utilization metrics** | Under-used GPU/CPU means a smaller instance or more models per instance |
| **SageMaker Debugger profiler** | Training bottlenecks |

### Purchasing options (task 4.2.6)

| Option | Fit |
|---|---|
| **On-Demand** | Unpredictable or short-term use |
| **Managed Spot Training** | Interruptible training jobs; use checkpoints (see [guide 13](13-SageMaker-Training.md)) |
| **SageMaker Savings Plans** | Commit to $/hour of SageMaker AI usage for 1 or 3 years; applies across instance families, Regions, and SageMaker AI components (training, endpoints, notebooks) |
| **Compute Savings Plans / Reserved Instances** | EC2, Fargate, Lambda workloads outside SageMaker AI |
| **Capacity reservations / training plans** | Guarantee scarce GPU capacity for planned work |

### Cost levers for inference

- **Serverless or asynchronous with scale to zero** for idle-heavy traffic (see [guide 19](19-Inference-Options.md)).
- **Multi-model endpoints** and **inference components** to pack many models onto shared instances.
- **Auto scaling** with sensible targets and scheduled scaling.
- **Batch transform** instead of endpoints for offline scoring.
- **Model compression**: quantization, distillation, **SageMaker Neo** compilation.
- **Delete idle endpoints**; tag everything.

### Foundation model costs (tasks 4.2.7, 4.2.9, 4.2.10)

| Lever | Effect |
|---|---|
| **Pick a smaller model** that meets quality | Biggest per-token saving |
| **Shorter prompts and capped max tokens** | Fewer input and output tokens |
| **Prompt caching** (where supported) | Reuses a repeated prompt prefix at reduced cost and latency |
| **Batch inference** | Lower price for non-real-time jobs |
| **Distillation / fine-tuned small model** | Replace an expensive large model on a narrow task |
| **RAG top K and chunk size** | Fewer retrieved tokens stuffed into prompts |
| **Provisioned Throughput** | Predictable cost for steady high volume (can be wasteful if under-used) |
| **Intelligent prompt routing** (where supported) | Sends simple requests to a cheaper model |
| **Embedding and vector costs** | Re-embedding entire corpora and vector store size add up; S3 Vectors for low-cost storage |
| **Agent loops** | Cap iterations and tool calls; monitor tokens per session |

### Cost visibility and control (task 4.2.5)

- **Cost allocation tags** (project, team, model) activated in Billing; **Cost Explorer** to analyze by tag.
- **AWS Budgets** with alerts (and budget actions) to cap spend.
- **AWS Trusted Advisor** for idle resources and best-practice checks.
- **Service Quotas** to understand limits (and prevent runaway scaling); Bedrock token-per-minute quotas.
- **Billing and Cost Management** data exports (Cost and Usage Report) for detailed analysis.

### Performance troubleshooting (task 4.2.2, 4.2.3)

- High `ModelLatency` → model or instance is too slow: bigger/accelerated instance, compile, optimize.
- High `OverheadLatency` → SageMaker AI overhead or cold start (serverless).
- Throttling / 429s → raise quotas, scale out, add retries with backoff.
- **CloudWatch dashboards** combine endpoint, Bedrock, and business metrics; **X-Ray** traces requests across API Gateway, Lambda, and downstream calls.

## Question patterns

> *"Find the most cost-effective instance type for a new endpoint with a latency target"* → **Inference Recommender**
> *"High-throughput transformer inference at lowest cost"* → **Inferentia2 (ml.inf2)** with Neuron
> *"Steady SageMaker AI usage across training and hosting for the next 3 years"* → **SageMaker Savings Plans**
> *"Track ML spend by team"* → **cost allocation tags + Cost Explorer**
> *"Alert when monthly SageMaker AI spend passes $5,000"* → **AWS Budgets**
> *"Bedrock bill grows with very long system prompts repeated on every call"* → **prompt caching** / shorten prompts
> *"Summarize documents overnight cheaper"* → **Bedrock batch inference**
> *"GPU utilization is 15% on a large endpoint"* → smaller instance, **inference components/MME**, or fewer instances

## Pocket card

| Keyword | Answer |
|---|---|
| Cheap DL inference | Inferentia2 (inf2) |
| Cheap DL training | Trainium (trn) / Spot |
| Compile for Inferentia/Trainium | Neuron SDK |
| Pick instance by load test | Inference Recommender |
| EC2/Lambda right-sizing | Compute Optimizer |
| Interruptible training | Managed Spot Training |
| Commit to SageMaker AI spend | SageMaker Savings Plans |
| Spend by team/project | Cost allocation tags + Cost Explorer |
| Spend alerts | AWS Budgets |
| Idle resources check | Trusted Advisor |
| Repeated long prompt prefix | Prompt caching |
| Offline FM jobs cheaper | Batch inference |
| Cross-service latency trace | X-Ray |

## Self-check

1. Which AWS chips target inference vs training?
2. What does Inference Recommender do that Compute Optimizer does not?
3. List four ways to reduce Bedrock token cost.

Reviewed: 2026-11-12. Sources: [Inference Recommender](https://docs.aws.amazon.com/sagemaker/latest/dg/inference-recommender.html), [SageMaker AI pricing and Savings Plans](https://aws.amazon.com/sagemaker/ai/pricing/), [Bedrock prompt caching](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-caching.html).
