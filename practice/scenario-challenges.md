# Scenario Challenges

Answer each challenge before expanding the explanation. These are original learning scenarios, not recalled exam questions.

For each answer, award yourself one point for the correct candidate, one for explaining the hard requirement, and one for rejecting the nearest alternative. Record confidence before revealing the explanation. A correct guess still needs review. Use [the diagnostic](diagnostic.md) for multiple-choice practice and the [design workshops](../labs/README.md) to apply the decisions.

## 1. Same features, two code paths

A recommendation model performs well offline but poorly online. Investigation shows the training pipeline computes "30-day spend" in Spark while the online service computes it in Java with slightly different logic. What should change?

<details>
<summary>Answer and reasoning</summary>

This is **training/serving skew**. Compute features once and store them in **SageMaker Feature Store**: the **offline store** for training (with point-in-time queries) and the **online store** for low-latency lookups at inference. Both paths read the same definitions. Retraining or a bigger model would not fix inconsistent inputs.

Review [Feature Store](../topic-guides/06-Feature-Store.md).

</details>

## 2. Thousands of tenant models

A SaaS company trains one small XGBoost model per customer: 8,000 models. Most are called a few times per day. Hosting each on its own endpoint is too expensive. What hosting pattern fits?

<details>
<summary>Answer and reasoning</summary>

A **multi-model endpoint (MME)**: all models share one container and fleet, and SageMaker AI loads each model from S3 on demand and caches popular ones. The trade-off is extra latency when a cold model loads. Serverless endpoints per model would multiply management; inference pipelines chain containers rather than host many models.

Review [inference options](../topic-guides/19-Inference-Options.md).

</details>

## 3. Format discipline

A legal team uses a Bedrock FM to draft clause summaries. Despite detailed prompts and few-shot examples, the output structure and tone vary. They have 3,000 high-quality example summaries. Facts come from the clause itself, not external knowledge. What should they try next?

<details>
<summary>Answer and reasoning</summary>

**Fine-tune** a supported base model on the 3,000 prompt/completion examples (JSONL in S3), then evaluate against a held-out set. The problem is behavior (format and tone), which fine-tuning addresses. RAG adds knowledge, which isn't the gap. Watch for catastrophic forgetting with modest epochs and broad evaluation; consider distillation later to reduce cost.

Review [Bedrock and FMs](../topic-guides/16-Bedrock-Foundation-Models.md).

</details>

## 4. Safe release

A new fraud model version is ready. The team wants to validate latency and prediction distributions on real traffic before any customer is affected, then roll out gradually with automatic rollback if errors rise. Design the release.

<details>
<summary>Answer and reasoning</summary>

First run a **shadow test**: production traffic is copied to the new variant; only the current model's responses go to customers. Compare latency, errors, and predictions. Then deploy with **blue/green traffic shifting** (canary or linear) and **auto-rollback tied to CloudWatch alarms** on error rate and latency. An A/B test would expose customers before validation; an all-at-once swap gives no safety margin.

Review [deployment strategies](../topic-guides/20-Deployment-Strategies-Scaling.md).

</details>

## 5. Private training

Compliance requires that training data never traverses the public internet and that the training container cannot make outbound calls even if code is compromised. Training reads from S3 and writes artifacts to S3. What configuration fits?

<details>
<summary>Answer and reasoning</summary>

Run the training job with **VPC configuration** in private subnets, add an **S3 gateway endpoint** (and interface endpoints as needed for ECR, CloudWatch Logs, KMS), and enable **network isolation** so the container has no outbound access; SageMaker AI still moves input and output data. Encrypt volumes and S3 with KMS, and consider **inter-container traffic encryption** for distributed jobs. A NAT gateway would allow internet egress, violating the requirement.

Review [containers, IaC, VPC](../topic-guides/21-Containers-IaC-VPC.md) and [security](../topic-guides/26-Security.md).

</details>

## 6. Hallucinating RAG assistant

A RAG assistant sometimes states policy details that are not in the retrieved passages. Evaluation shows retrieval is returning the right documents. What should be added?

<details>
<summary>Answer and reasoning</summary>

Since retrieval is fine, focus on generation faithfulness. Add a **Bedrock Guardrails contextual grounding check** to block responses that aren't grounded in the sources, tighten the prompt to answer only from context, lower temperature, and track **faithfulness** in Bedrock knowledge base evaluations. Changing the vector store or chunking targets a retrieval problem that evaluation already ruled out.

Review [GenAI evaluation](../topic-guides/17-GenAI-Evaluation.md) and [guardrails](../topic-guides/27-Responsible-AI-Guardrails.md).

</details>

## 7. Endpoint bill shock

A real-time endpoint runs four ml.p4d instances around the clock. CloudWatch shows GPU utilization of 10–15%, and traffic is heavy only during business hours. Requests must complete in under 1 second. Propose cost reductions.

<details>
<summary>Answer and reasoning</summary>

Run **Inference Recommender** to find a smaller or cheaper instance type that meets latency (for example G-family GPUs or **Inferentia2** after Neuron compilation). Add **auto scaling** with target tracking plus **scheduled scaling** for business hours. If more models exist, pack them with **inference components**. For steady remaining usage, consider **SageMaker Savings Plans**. Serverless isn't an option because the model needs a GPU; asynchronous inference doesn't fit a sub-second synchronous requirement.

Review [cost and performance](../topic-guides/25-Cost-Performance.md).

</details>

## 8. Agent goes wrong

An internal agent built with an open-source framework calls several internal APIs. Occasionally it loops, repeats tool calls, and times out. The team also wants each user session isolated and memory kept between sessions. What should they use?

<details>
<summary>Answer and reasoning</summary>

Host it on **Amazon Bedrock AgentCore Runtime** (framework-agnostic, session isolation), use **AgentCore Memory** for short- and long-term memory, expose APIs through **AgentCore Gateway**, and use **AgentCore Observability** to trace model and tool calls to find the loop. Add limits on iterations and tool calls, and alarms on tool failures and token usage. Bedrock Agents (now Agents Classic) uses its own orchestration rather than an arbitrary framework, and it is closed to new sign-ups and in maintenance mode, so it is not the place to start a new agent.

Review [RAG and agents in production](../topic-guides/23-RAG-Agents-Production.md) and [monitoring](../topic-guides/24-Model-Monitoring.md).

</details>
