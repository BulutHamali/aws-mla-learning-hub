# Section 10: Choosing a Modeling Approach

## The idea

You need a cake. You can buy one at the store (an **AI service**), buy a cake mix and add your own frosting (a **foundation model** with prompts, RAG, or light fine-tuning), use a proven recipe with your own ingredients (a **SageMaker AI built-in algorithm** or **JumpStart** model), or invent a recipe from scratch (**custom training**). Each step down gives more control and costs more time, data, and skill.

The exam rewards picking the **highest-level option that still meets the requirement**, especially when the question says "least operational overhead" or "fastest."

## Core concepts

### The build-vs-buy ladder

| Level | Option | You provide | Pick when |
|---|---|---|---|
| 1 | **AWS AI services** (Rekognition, Textract, Comprehend, Transcribe, Translate, Polly, Lex, Personalize) | API calls, sometimes a little labeled data for custom versions | The task is common and the service does it (see [guide 11](11-AWS-AI-Services.md)) |
| 2 | **Amazon Bedrock FMs** with prompt engineering | Prompts | Generative tasks: summarize, chat, extract, classify with no training |
| 3 | Bedrock + **RAG** | Documents in a knowledge base | The model needs your private or current facts |
| 4 | Bedrock **fine-tuning / distillation / continued pre-training** | Training data | The model needs a new style, format, or domain behavior that prompting cannot reach |
| 5 | **SageMaker JumpStart** | Pick a pre-trained model, optionally fine-tune | Open-weight models you want to host and control, or solution templates |
| 6 | **SageMaker AI built-in algorithms / AutoML (Autopilot via Canvas)** | Your tabular, image, or text data | Classic ML on your own data with minimal code |
| 7 | **Custom training** (script mode or your own container) | Code and data | Unique architectures or full control |

**THE trap:** "Extract text and tables from scanned invoices with least effort" → **Textract**, not a custom CNN on SageMaker AI. Level 1 beats level 7 when it fits.

### RAG vs fine-tuning vs prompt engineering

| Requirement | Best fit | Why |
|---|---|---|
| Answer from company documents that change weekly | **RAG** | Update the index, no retraining; can cite sources |
| Consistent tone, format, or task behavior | **Fine-tuning** | Changes how the model responds |
| Domain vocabulary across millions of documents | **Continued pre-training** | Teaches the domain language with unlabeled text |
| Smaller, cheaper, faster model with similar quality on one task | **Distillation** | A large teacher trains a small student |
| Quick improvement with no data pipeline | **Prompt engineering** (instructions, few-shot examples, chain-of-thought) | Cheapest and fastest to try first |

Usual order of attempts: **prompt engineering → RAG → fine-tuning**. Combine them when needed.

**THE trap:** "Model gives outdated answers about this month's pricing" → **RAG** (fresh knowledge). Fine-tuning bakes in a snapshot that goes stale.

### Choosing among FMs (task 2.1.1)

Compare candidates on: **task quality** (evaluate on your own data, see [guide 17](17-GenAI-Evaluation.md)), **modality** (text, image, multimodal), **context window**, **latency**, **price per token**, **language support**, **customization support**, and **Regional availability**. Smaller models are often good enough and much cheaper for classification or extraction.

### Interpretability vs performance

| Need | Lean toward |
|---|---|
| Regulators must understand each decision | Linear/logistic regression, decision trees, or a complex model plus **Clarify SHAP explanations** |
| Highest accuracy on tabular data | Gradient-boosted trees (XGBoost, LightGBM, CatBoost), AutoGluon ensembles |
| Unstructured data (images, audio, text) | Deep learning or pre-trained models |

### Cost and latency trade-offs (tasks 2.1.6, 2.1.7)

- Bigger models are usually slower and costlier per prediction. Ask whether the accuracy gain is worth it.
- **Ensembles** improve accuracy but multiply inference cost.
- Smaller or distilled models, quantization, and compiled models (SageMaker Neo) cut latency and cost.
- For FMs, **token count drives cost**: shorter prompts, smaller models, prompt caching, and batch inference all help (see [guide 25](25-Cost-Performance.md)).

## Question patterns

> *"Detect inappropriate content in uploaded images, no ML team"* → **Rekognition content moderation**
> *"Support bot must answer from internal wiki that changes daily"* → **Bedrock + Knowledge Base (RAG)**
> *"Responses must always follow the company's JSON schema and tone; prompting is inconsistent"* → **fine-tuning**
> *"Reduce cost of a large FM that works well on one narrow task"* → **distillation** or a smaller model
> *"Deploy an open-weight LLM in your own VPC with full control over instances"* → **SageMaker JumpStart** to a SageMaker AI endpoint
> *"Bank must explain each credit decision"* → interpretable model or **Clarify SHAP**
> *"Tabular churn prediction, minimal ML expertise"* → **SageMaker Canvas / Autopilot** or built-in XGBoost

## Pocket card

| Keyword | Answer |
|---|---|
| Common task, least effort | AWS AI service |
| Generate/summarize/chat, no training | Bedrock + prompt engineering |
| Private or changing knowledge | RAG |
| Style, format, behavior | Fine-tuning |
| Domain language, unlabeled corpus | Continued pre-training |
| Cheaper small model, same task | Distillation |
| Open-weight model, own infrastructure | JumpStart |
| Tabular, minimal code | Built-in XGBoost / Canvas AutoML |
| Must explain decisions | Interpretable model or Clarify SHAP |
| Try first | Prompt engineering |

## Self-check

1. Order these from least to most effort: custom training, Textract, Bedrock prompt, fine-tuning.
2. Why does RAG beat fine-tuning for facts that change weekly?
3. Name four criteria for choosing an FM.

Reviewed: 2026-11-12. Sources: [Bedrock model customization](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html), [SageMaker JumpStart](https://docs.aws.amazon.com/sagemaker/latest/dg/studio-jumpstart.html), [Choosing a generative AI service (AWS decision guide)](https://docs.aws.amazon.com/decision-guides/latest/generative-ai-on-aws-how-to-choose/guide.html).
