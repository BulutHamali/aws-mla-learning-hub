# Section 16: Amazon Bedrock & Foundation Models

## The idea

Amazon Bedrock is a single, serverless API to many foundation models from AWS (Amazon Nova, Titan) and other providers (Anthropic, Meta, Mistral, Cohere, and more). You don't manage servers or GPUs. You send a prompt, you get a response, and you pay per token (or for reserved capacity). On top of the models, Bedrock adds the building blocks for real apps: knowledge bases for RAG, agents, guardrails, evaluations, prompt management, and model customization.

Think of Bedrock as renting a team of expert writers through one agency. You choose which writer fits the job, give clear instructions (prompts), hand them reference files (RAG), and if needed, send one for specialized training (customization).

## Core concepts

### Calling models

- **InvokeModel**: model-specific request body.
- **Converse API**: one consistent message format across models, with tool use (function calling) and system prompts. Prefer it when you might switch models.
- **Streaming** variants return tokens as they are generated (lower perceived latency).
- **Batch inference**: submit a JSONL file in S3 for asynchronous processing at a lower price than on-demand. Good for large offline jobs.
- **Model access** must be enabled per model, per Region, before you can call it.

### Inference parameters

| Parameter | Effect |
|---|---|
| **Temperature** | Higher = more random and creative; lower = more focused and repeatable |
| **Top P / Top K** | Limit sampling to the most likely tokens |
| **Max tokens** | Caps response length (and cost) |
| **Stop sequences** | End generation at a marker |

**THE trap:** "Responses must be consistent and factual for the same input" → **lower temperature**. Temperature does not add knowledge; for missing facts use RAG.

### Prompt engineering (task 2.2.8)

- **Zero-shot**: instructions only.
- **Few-shot**: include examples of input → desired output.
- **Chain-of-thought**: ask the model to reason step by step.
- **System prompt**: sets role, rules, and format.
- **Structured output**: ask for JSON with a schema; validate it.
- **Prompt templates** with variables, versioned in **Bedrock Prompt Management** (see [guide 23](23-RAG-Agents-Production.md)).

Prompt risks: **prompt injection** (user text overrides instructions) and **jailbreaks**. Mitigate with guardrails, input validation, and separating instructions from user content (see [guide 27](27-Responsible-AI-Guardrails.md)).

### Customization options

| Method | Data | Changes | Use when |
|---|---|---|---|
| **Fine-tuning** | Labeled prompt/completion pairs (JSONL) | Task behavior, format, tone | Prompting cannot reliably produce the output |
| **Continued pre-training** | Unlabeled domain text | Domain knowledge and vocabulary | Specialized field language (see note below) |
| **Distillation** | Prompts; a teacher model generates responses | A smaller student model learns the teacher's behavior on your use case | Lower cost and latency with similar quality |
| **Reinforcement fine-tuning** | Prompts plus a reward/grading function | Behavior optimized against feedback | Correctness can be graded automatically |

Note (checked 2026-11-12): Bedrock's customization overview currently lists supervised fine-tuning, reinforcement fine-tuning, and distillation. Continued pre-training is still named in the MLA-C02 exam guide (task 1.2.9), so know the concept, but check current Bedrock model support before relying on it; for Amazon Nova models it is also offered through SageMaker AI.

Notes:
- Customization creates a **custom model** in your account; the base model is unchanged.
- Training data and outputs live in your S3 buckets; encrypt with KMS and use VPC settings for the job if required.
- **Catastrophic forgetting**: fine-tuning too hard on narrow data can degrade general abilities. Use modest epochs and learning rates, mix in general data, and evaluate broadly (task 2.2.5).
- Check which base models support which customization method in your Region.

### Importing and hosting models

| Option | What it is |
|---|---|
| **On-demand** | Pay per token; shared capacity; quotas on tokens and requests per minute |
| **Cross-Region inference profiles** | Route requests across Regions for higher throughput and resilience; review data residency |
| **Provisioned Throughput** | Reserve model units for steady, high-volume workloads; historically needed to serve many custom models |
| **Custom Model Import** | Bring open-weight model weights you trained elsewhere (for example, Llama or Mistral architectures) into Bedrock and call them serverlessly |
| **Bedrock Marketplace** | Deploy additional specialized models onto managed endpoints |
| **SageMaker JumpStart / SageMaker AI endpoints** | Host open models yourself when you need instance-level control |

**THE trap:** "Fine-tuned an open-weight model on SageMaker AI and want to serve it serverlessly through the Bedrock API" → **Bedrock Custom Model Import**.

**THE trap:** "ThrottlingException under steady heavy load on on-demand" → request quota increases, use **cross-Region inference**, or buy **Provisioned Throughput**; add client retries with backoff.

### Other Bedrock building blocks (covered elsewhere)

| Feature | Guide |
|---|---|
| Knowledge Bases (RAG) | [09](09-Embeddings-RAG-Data.md), [23](23-RAG-Agents-Production.md) |
| Agents, AgentCore, Flows | [23](23-RAG-Agents-Production.md) |
| Evaluations | [17](17-GenAI-Evaluation.md) |
| Guardrails | [27](27-Responsible-AI-Guardrails.md) |
| API keys vs IAM credentials | [26](26-Security.md) |

## Question patterns

> *"Use several FMs from different providers without managing infrastructure"* → **Bedrock**
> *"Switch between models without rewriting request code"* → **Converse API**
> *"Summarize 2 million documents overnight, lowest cost"* → **Bedrock batch inference**
> *"Same question gets different answers each time"* → **lower temperature**
> *"Teach the model to output a specific report format; examples available"* → **fine-tuning**
> *"Make a smaller model as good as a big one for our use case"* → **distillation**
> *"Serve a model trained outside AWS through Bedrock"* → **Custom Model Import**
> *"Predictable, high-volume production traffic on a custom model"* → **Provisioned Throughput**

## Pocket card

| Keyword | Answer |
|---|---|
| Many FMs, serverless, one API | Bedrock |
| Model-agnostic request format | Converse API |
| Large offline FM job, cheaper | Batch inference |
| More deterministic output | Lower temperature |
| Examples in the prompt | Few-shot |
| Labeled pairs → new behavior | Fine-tuning |
| Unlabeled domain text | Continued pre-training |
| Teacher → student | Distillation |
| Fine-tuning damaged general skills | Catastrophic forgetting |
| Bring external weights | Custom Model Import |
| Reserved capacity | Provisioned Throughput |
| Throughput across Regions | Cross-Region inference profile |
| Must enable first | Model access |

## Self-check

1. When is fine-tuning the wrong answer for a knowledge problem?
2. What is catastrophic forgetting and how do you reduce it?
3. Name two ways to handle throttling on Bedrock on-demand.

Reviewed: 2026-11-12. Sources: [Bedrock user guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html), [Model customization](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html), [Custom Model Import](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html), [Batch inference](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html).
