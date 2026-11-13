# Section 08: Sensitive Data

## The idea

Before data goes into a model, ask: if this model or its training set leaked, whose privacy would be exposed? Models can memorize. A fine-tuned FM can repeat a customer's phone number verbatim. So sensitive data handling is three steps: **find it, reduce it, and lock up what remains.**

## Core concepts

### Find it

| Tool | Finds | Signal words |
|---|---|---|
| **Amazon Macie** | Sensitive data (PII, credentials, financial data) in **S3 buckets** using ML and pattern matching; also flags public or unencrypted buckets | "discover PII across S3," "data inventory" |
| **Amazon Comprehend PII detection** | PII entities **inside text** (names, addresses, SSNs) via `DetectPiiEntities` / `ContainsPiiEntities`; can redact in batch jobs | "redact PII from text before training" |
| **Amazon Comprehend Medical** | Protected health information (PHI) and medical entities in clinical text | "PHI," "clinical notes" |
| **Amazon Transcribe PII redaction** | PII in call transcripts | "redact sensitive info from call recordings" |
| **Amazon Bedrock Guardrails sensitive information filters** | PII in FM prompts and responses at runtime (block or mask) | "mask PII in chatbot answers" (see [guide 27](27-Responsible-AI-Guardrails.md)) |

**THE trap:** Macie scans **S3**. It does not redact text inside your pipeline. If the requirement is "remove names from documents before fine-tuning," think **Comprehend PII redaction** (or a Glue/DataBrew transform), not Macie.

### Reduce it

| Technique | What it does | Reversible? |
|---|---|---|
| **Deletion** | Drop the column entirely | No; best if the model does not need it |
| **Masking / redaction** | Replace with `***` or an entity type like `[NAME]` | No |
| **Tokenization (pseudonymization)** | Replace with a consistent surrogate ID; mapping kept in a secure vault | Yes, with the mapping |
| **Hashing** | One-way transform (add a salt) | No, but consistent for joins |
| **Generalization** | Exact age → age band; full ZIP → first 3 digits | No |
| **Aggregation / differential privacy** | Statistics instead of individual records | No |

DataBrew and Glue have built-in PII detection and masking transforms; Glue has a **Detect PII** transform for ETL.

### Lock up what remains

- **Encryption at rest**: S3 SSE-KMS, encrypted EBS volumes for training and endpoints, KMS keys for Feature Store and SageMaker AI artifacts.
- **Encryption in transit**: TLS everywhere; **inter-container traffic encryption** for distributed training (see [guide 26](26-Security.md)).
- **Access control**: IAM least privilege, S3 bucket policies, Lake Formation column/row permissions.
- **Data residency**: keep data and processing in the Regions that compliance requires; Bedrock cross-Region inference profiles route requests across Regions, so check them against residency rules.
- **Retention**: S3 lifecycle rules to expire raw sensitive data once processed.

## Question patterns

> *"Find which S3 buckets contain credit card numbers"* → **Macie**
> *"Remove customer names and emails from support transcripts before training a model"* → **Comprehend PII detection/redaction** (or Transcribe redaction at transcription time)
> *"Analysts need to join datasets on customer ID without seeing real IDs"* → **tokenization or salted hashing**
> *"Clinical notes must have PHI identified"* → **Comprehend Medical**
> *"Chatbot must never return a social security number"* → **Bedrock Guardrails** sensitive information filter
> *"Training data must stay in the EU"* → keep S3, training, and inference in EU Regions; review cross-Region inference settings

## Pocket card

| Keyword | Answer |
|---|---|
| Discover PII in S3 | Macie |
| Detect/redact PII in text | Comprehend PII |
| PHI in medical text | Comprehend Medical |
| Redact PII in call transcripts | Transcribe PII redaction |
| PII in FM inputs/outputs | Bedrock Guardrails |
| Reversible surrogate IDs | Tokenization |
| Consistent irreversible join key | Salted hash |
| Age → age range | Generalization |
| Column-level data lake access | Lake Formation |
| Keys for encryption | AWS KMS |

## Self-check

1. Why is Macie not the answer for redacting PII inside a text pipeline?
2. When would you tokenize instead of mask?
3. Name two places encryption must be configured for a SageMaker AI training job.

Reviewed: 2026-11-12. Sources: [Amazon Macie](https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html), [Comprehend PII](https://docs.aws.amazon.com/comprehend/latest/dg/pii.html), [Glue Detect PII](https://docs.aws.amazon.com/glue/latest/dg/detect-PII.html).
