# Section 19: Inference Options

## The idea

Serving predictions is like running a food business. A **real-time endpoint** is a restaurant with staff always on duty: instant service, but you pay rent even when empty. **Serverless Inference** is a pop-up kitchen that appears when customers show up: no rent when idle, but the first customer may wait while the stove heats up. **Asynchronous inference** is a catering order: you drop off a big request, get a ticket, and are notified when it's ready. **Batch transform** is cooking for an event: process a whole dataset at once, then close the kitchen.

The exam gives you **traffic pattern, payload size, latency need, and processing time**. Those four facts pick the option.

## Core concepts

### The four SageMaker AI inference options

| Option | Payload | Processing time | Scales to zero? | Best for |
|---|---|---|---|---|
| **Real-time** | Up to 25 MB | Up to 60 s (longer for streaming responses) | Not by default; can with inference components | Steady traffic, low latency, GPUs, sustained throughput |
| **Serverless** | Up to 4 MB | Up to 60 s | **Yes** (pay per use) | Intermittent or unpredictable traffic that tolerates **cold starts** |
| **Asynchronous** | Up to 1 GB | Up to 1 hour | **Yes** (scale to 0 instances) | Large payloads, long processing, near-real-time, queue requests |
| **Batch transform** | Large datasets in S3 (GBs) | Days | No persistent endpoint | Offline scoring of a whole dataset; no endpoint needed |

Numbers checked 2026-11-12 against the [SageMaker AI deployment options page](https://docs.aws.amazon.com/sagemaker/latest/dg/deploy-model-options.html). Limits change, so verify before relying on them.

**THE trap:** "Score 50 million records every night; no need for an always-on endpoint" → **batch transform**. "Predictions in milliseconds for a website" → **real-time**.

**THE trap:** "Requests carry 500 MB video files and take 20 minutes" → **asynchronous inference** (1 GB, 1 hour). Real-time and serverless can't take that payload or duration.

### Serverless Inference specifics

- Memory 1–6 GB; **no GPUs**.
- Up to 200 max concurrency per endpoint (account-level Regional limits apply).
- Cold starts after idle; **Provisioned Concurrency** keeps capacity warm for predictable bursts.
- Not supported: GPUs, VPC configuration, multi-model endpoints, Model Monitor, data capture, multiple production variants, network isolation.

**THE trap:** "Low, sporadic traffic, but the model needs a GPU" → not Serverless. Consider **asynchronous inference** with scale to zero, or a small real-time GPU endpoint.

### Asynchronous inference specifics

- Requests are queued internally; input payload sits in S3, the call returns an output S3 location.
- **SNS** notifications on success or error.
- Auto scaling can go to **zero instances** when the queue is empty (scale on `ApproximateBacklogSizePerInstance`).

### Batch transform specifics

- Reads input from S3, writes `.out` files to S3.
- **Mini-batches**, `MaxPayloadInMB`, `MaxConcurrentTransforms`, and `SplitType=Line` control throughput.
- **Join source** (`JoinSource=Input`) attaches predictions to the original records.
- Can filter input/output fields with `InputFilter` / `OutputFilter`.

### Hosting many models efficiently

| Pattern | What it is | Use when |
|---|---|---|
| **Multi-model endpoint (MME)** | Many models share one container and one fleet; loaded from S3 on demand | **Thousands of similar models** (one per customer) with infrequent access; same framework |
| **Multi-container endpoint** | Up to 15 different containers on one endpoint, invoked directly or in sequence | Different frameworks behind one endpoint |
| **Inference pipeline** | 2–15 containers in a **serial chain** (preprocess → predict → postprocess) | Reuse the same feature transforms at inference as in training |
| **Inference components** | Pack several models onto one endpoint with per-model resource allocation and scaling, including scale to zero | Many FMs or models sharing GPU instances efficiently |

**THE trap:** "One model per customer, 5,000 customers, most models rarely called, reduce cost" → **multi-model endpoint**. "Preprocessing with scikit-learn then XGBoost, in sequence" → **inference pipeline**.

### Where else models run (task 3.1.1)

| Target | Use when |
|---|---|
| **Amazon Bedrock** | FMs as an API, Custom Model Import |
| **SageMaker AI endpoints** | Managed hosting with monitoring and deployment guardrails |
| **Amazon EKS / ECS** | Team already standardizes on containers and Kubernetes |
| **AWS Lambda** | Very small models, simple and spiky traffic (container image up to 10 GB, no GPU) |
| **Edge devices** | Compile with **SageMaker Neo** to optimize for the target hardware |

### Large models on SageMaker AI

- **Large model inference (LMI) containers** with vLLM / TensorRT-LLM style optimizations, tensor parallelism across GPUs.
- **Response streaming** for token-by-token output.
- Instance families: GPU (G, P) or **AWS Inferentia (Inf2)** for cost-efficient inference (see [guide 25](25-Cost-Performance.md)).

## Question patterns

> *"Website needs fraud scores under 100 ms, steady traffic all day"* → **real-time endpoint**
> *"Internal tool used a few times a day, minimize cost, small payloads, can tolerate cold starts"* → **Serverless Inference**
> *"Medical images of 300 MB, inference takes 15 minutes, notify when done"* → **asynchronous inference + SNS**
> *"Monthly scoring of the full customer table in S3"* → **batch transform**
> *"Thousands of per-tenant models with the same framework"* → **multi-model endpoint**
> *"Same preprocessing code at training and inference, chained containers"* → **inference pipeline**
> *"Run an image model on factory cameras with limited hardware"* → **SageMaker Neo** compile for edge
> *"Several LLMs share GPUs on one endpoint and idle models should scale to zero"* → **inference components**

## Pocket card

| Keyword | Answer |
|---|---|
| Low latency, steady traffic | Real-time |
| Intermittent traffic, pay per use, no GPU | Serverless |
| Payload up to 1 GB / up to 1 hour | Asynchronous |
| Whole dataset, offline | Batch transform |
| Cold start fix on serverless | Provisioned Concurrency |
| Async scale to zero | Backlog-based auto scaling |
| Thousands of similar models | Multi-model endpoint |
| Different frameworks, one endpoint | Multi-container endpoint |
| Serial preprocess → model | Inference pipeline |
| Several FMs sharing GPUs | Inference components |
| Edge hardware | SageMaker Neo |
| Attach predictions to input rows | Batch transform JoinSource |

## Self-check

1. Give the four facts that decide between the four inference options.
2. Why can't a GPU model use Serverless Inference?
3. When is an inference pipeline better than putting preprocessing in the client?

Reviewed: 2026-11-12. Sources: [Deployment options](https://docs.aws.amazon.com/sagemaker/latest/dg/deploy-model-options.html), [Serverless Inference](https://docs.aws.amazon.com/sagemaker/latest/dg/serverless-endpoints.html), [Asynchronous Inference](https://docs.aws.amazon.com/sagemaker/latest/dg/async-inference.html), [Multi-model endpoints](https://docs.aws.amazon.com/sagemaker/latest/dg/multi-model-endpoints.html).
