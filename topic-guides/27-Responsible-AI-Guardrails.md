# Section 27: Responsible AI & Guardrails

## The idea

A model can be accurate and still cause harm: it can treat groups unfairly, make up facts, leak private data, or be talked into saying things it shouldn't. Responsible AI is the set of checks around the model that keep it **fair, truthful, safe, private, transparent, and accountable**. On AWS, the main tools are **SageMaker Clarify** for fairness and explainability in classic ML, **Amazon Bedrock Guardrails** for runtime safety in GenAI, and **human review** for decisions that matter.

## Core concepts

### Responsible AI dimensions

| Dimension | Question | AWS tools |
|---|---|---|
| **Fairness** | Do outcomes differ unfairly across groups? | Clarify bias metrics (pre- and post-training), bias drift monitor |
| **Explainability** | Can we say why the model decided this? | Clarify SHAP, model cards |
| **Privacy and security** | Is personal data protected? | PII filters, Macie, KMS, IAM (see [guides 08](08-Sensitive-Data.md), [26](26-Security.md)) |
| **Safety** | Does it avoid harmful content? | Bedrock Guardrails content filters |
| **Veracity and robustness** | Is it truthful and stable? | Contextual grounding checks, Automated Reasoning checks, evaluations |
| **Controllability** | Can we steer and stop it? | Guardrails, agent confirmation steps, human review |
| **Transparency and governance** | Is it documented and auditable? | SageMaker Model Cards, Model Registry lineage, AWS AI Service Cards, CloudTrail |

### Amazon Bedrock Guardrails (task 4.3.9)

Guardrails evaluate **user inputs** and **model outputs** against configurable policies:

| Policy | What it does | Example |
|---|---|---|
| **Content filters** | Block hate, insults, sexual content, violence, misconduct at chosen strengths; includes **prompt attack** detection (jailbreaks, prompt injection); can apply to text and images | Block toxic replies and jailbreak attempts |
| **Denied topics** | Natural-language definitions of topics to refuse | "No investment advice" for a banking bot |
| **Word filters** | Exact words/phrases, plus a managed profanity list | Competitor names, slurs |
| **Sensitive information filters** | Detect PII (built-in types) and custom regex; **block or mask** | Mask phone numbers and account IDs in answers |
| **Contextual grounding check** | Scores whether a response is **grounded** in the provided source and **relevant** to the query; blocks below thresholds | Stop RAG hallucinations |
| **Automated Reasoning checks** | Validates responses against formal rules derived from your policy documents | Verify an HR answer follows the written leave policy |

Usage notes:
- Attach a guardrail to model invocations, knowledge bases, and agents, or call the **ApplyGuardrail API** to check any text (including text from models outside Bedrock).
- Guardrails are **versioned**; reference a specific version in production.
- Blocked requests return a configured message; interventions appear in **CloudWatch metrics** and traces.

**THE trap:** "RAG chatbot sometimes states facts not in the retrieved documents" → **contextual grounding check**. "Chatbot must refuse to discuss medical diagnoses" → **denied topic**. "Mask customer emails in responses" → **sensitive information filter (mask)**.

**THE trap:** "Apply the same safety policy to a self-hosted model on SageMaker AI" → **ApplyGuardrail API**, not by changing the model.

### Fairness in classic ML

- Measure **pre-training** bias in data (CI, DPL) and **post-training** bias in predictions (DPPL, disparate impact) with **Clarify** (see [guide 07](07-Data-Quality-Labeling-Bias.md)).
- Mitigate with more representative data, resampling or reweighting, removing proxy features, threshold adjustments per business policy, and continuous **bias drift** monitoring (see [guide 24](24-Model-Monitoring.md)).

### Human oversight

- Route **low-confidence** or **high-impact** predictions to human reviewers before action.
- Use human evaluation for subjective GenAI quality (see [guide 17](17-GenAI-Evaluation.md)).
- For agents: require **user confirmation** before actions with side effects (Bedrock Agents Classic supports confirmation for action groups and return of control; with AgentCore, enforce it in your agent code, tool policies, and Gateway).

### Documentation

- **SageMaker Model Cards**: intended use, risk rating, training details, evaluation results.
- **AWS AI Service Cards**: AWS's documentation of intended use and limitations for its AI services.
- Keep evaluation results, guardrail versions, and prompt versions linked to each release.

## Question patterns

> *"Block requests trying to make the bot ignore its instructions"* → **Guardrails prompt attack filter**
> *"Bot must never give legal advice"* → **denied topic**
> *"Redact account numbers from generated responses but still answer"* → **sensitive information filter with masking**
> *"Detect hallucinations relative to retrieved context"* → **contextual grounding check**
> *"Check answers against company policy rules with formal logic"* → **Automated Reasoning checks**
> *"Same safety rules for a model hosted outside Bedrock"* → **ApplyGuardrail API**
> *"Loan model must be checked for disparate impact by gender"* → **Clarify post-training bias**
> *"Document intended use and limitations for auditors"* → **SageMaker Model Cards**

## Pocket card

| Keyword | Answer |
|---|---|
| Harmful content categories | Content filters |
| Jailbreak / prompt injection | Prompt attack filter |
| Refuse a subject | Denied topics |
| Specific words | Word filters |
| PII block or mask | Sensitive information filters |
| Hallucination vs sources | Contextual grounding check |
| Policy rules, formal verification | Automated Reasoning checks |
| Guardrail for non-Bedrock model | ApplyGuardrail API |
| Fairness metrics | SageMaker Clarify |
| Fairness over time | Bias drift monitor |
| Model documentation | Model Cards |
| Confirm agent actions | User confirmation / return of control |

## Self-check

1. Which Guardrails policy would you use for each: competitor names, investment advice, phone numbers, hallucinations?
2. How can you apply Guardrails to a model that isn't on Bedrock?
3. Name three responsible AI dimensions and one AWS tool for each.

Reviewed: 2026-11-12. Sources: [Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html), [ApplyGuardrail API](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-use-independent-api.html), [Clarify](https://docs.aws.amazon.com/sagemaker/latest/dg/clarify-configure-processing-jobs.html), [Model Cards](https://docs.aws.amazon.com/sagemaker/latest/dg/model-cards.html).
