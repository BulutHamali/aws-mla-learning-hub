# Section 26: Security for ML and AI Workloads

## The idea

An ML system has more doors than a normal app: the training data bucket, the notebook, the training job, the model artifact, the container image, the endpoint, the pipeline, and now prompts and agent tools. Security means each door has exactly one key holder (least privilege), every visit is written in a logbook (auditing), the hallways are private (network isolation), and anything valuable is in a safe (encryption).

## Core concepts

### Identities and roles (tasks 4.3.2, 4.3.3)

| Role / identity | Who uses it | Grants |
|---|---|---|
| **SageMaker AI execution role** | Training jobs, processing jobs, endpoints, pipelines, Studio user profiles | Read training data from S3, write artifacts, pull from ECR, write CloudWatch Logs, use KMS keys |
| **Human user roles** (via IAM Identity Center or federation) | Data scientists, ML engineers | Studio access, start jobs, but not necessarily read production data |
| **Service roles for Bedrock** | Knowledge base ingestion, model customization jobs, agents | Read S3 data sources, invoke embedding models, write to vector stores, call Lambda action groups |
| **CI/CD roles** | CodePipeline, CodeBuild | Build images, deploy stacks, register models |

Key ideas:
- The job runs with the **execution role you pass**, so the caller needs **`iam:PassRole`** for that role.
- **SageMaker Role Manager** generates least-privilege roles from ML personas (data scientist, MLOps) and activities.
- Scope S3 access to specific prefixes; use **condition keys** (for example `sagemaker:VpcSubnets`, `sagemaker:NetworkIsolation`, `sagemaker:VolumeKmsKey`) to force secure settings when jobs are created.
- **Bucket policies** can restrict access to specific roles or VPC endpoints (`aws:SourceVpce`).
- **AWS Organizations SCPs** enforce guardrails across accounts (for example, deny endpoints without VPC config, or limit Bedrock models).

**THE trap:** "AccessDenied when a training job reads S3" → the **execution role** lacks `s3:GetObject` (or the KMS key policy doesn't allow decrypt), not the data scientist's user permissions.

**THE trap:** "Require that every training job runs in a VPC with network isolation" → IAM policy **condition keys** on `CreateTrainingJob` (deny if not set), applied via identity policies or SCPs.

### Credentials for foundation models (task 4.3.8)

| Credential | Fit |
|---|---|
| **IAM roles / temporary credentials (SigV4)** | Default for applications on AWS (Lambda, ECS, EC2 roles) |
| **Short-term Bedrock API key** | Bearer token valid up to 12 hours (or the session's length), inherits the generating principal's permissions; AWS recommends these over long-term keys for production |
| **Long-term Bedrock API key** | Tied to an IAM user with an expiration you set; AWS positions it for exploration only |

Control API key use with `bedrock:CallWithBearerToken` and the `bedrock:bearerTokenType` condition key; limit long-term key age with `iam:ServiceSpecificCredentialAgeDays`.

### Encryption

- **At rest**: SSE-KMS for S3 data and model artifacts; KMS keys for training/processing **ML storage volumes**, endpoints, Feature Store, notebooks, Bedrock custom models, knowledge base vector stores.
- **In transit**: TLS for APIs; **inter-container traffic encryption** for distributed training (costs some speed).
- **KMS key policies** must allow the execution role to use the key.
- **Secrets Manager** for database passwords and third-party API keys used by pipelines or agent tools.

### Network isolation (task 4.3.6)

See [guide 21](21-Containers-IaC-VPC.md) for details. Summary: private subnets, security groups, **VPC endpoints** for S3, SageMaker AI API/Runtime, Bedrock, ECR, CloudWatch, KMS, STS; **network isolation** mode for training and models that must not call out; Studio in **VPC-only** mode.

### Auditing and compliance (task 4.3.4)

| Tool | Records |
|---|---|
| **AWS CloudTrail** | Who called which API (CreateEndpoint, InvokeModel, DeleteModel), when, from where |
| **AWS Config** | Resource configuration history and compliance rules (for example, "SageMaker AI endpoints must use KMS," "notebooks without direct internet access") |
| **CloudWatch Logs** | Application and container logs |
| **Bedrock model invocation logging** | Prompt and response content |
| **Model Registry lineage, model cards** | Which data and code produced which model |
| **Amazon Macie** | Sensitive data exposure in S3 |

### Securing the pipeline (task 4.3.1)

- **Amazon CodeGuru Security / Reviewer** scans source code for vulnerabilities and secrets.
- **Amazon Inspector** scans **ECR container images** (and Lambda functions) for known CVEs.
- Pin base images and dependencies; use **CodeArtifact** for approved packages.
- Separate accounts for dev, staging, prod; deploy roles only in CI/CD.

### ML-specific risks (tasks 4.3.5, 4.3.7)

| Risk | Mitigation |
|---|---|
| **Data poisoning** (malicious training data) | Validate and track data sources, restrict write access, data quality checks |
| **Model theft / extraction** | Private endpoints, auth, rate limiting, monitor unusual query patterns |
| **Prompt injection / jailbreaks** | Bedrock Guardrails prompt attack filters, separate system instructions from user content, least-privilege agent tools |
| **Sensitive data leakage in outputs** | Guardrails PII filters, remove PII before training (see [guide 08](08-Sensitive-Data.md)) |
| **Over-permissioned agents** | Scope each tool's IAM role; confirm before destructive actions; AgentCore Identity for delegated auth |
| **Supply chain** (malicious packages or model weights) | Scan images, trusted model sources, CodeArtifact |

## Question patterns

> *"Training job can't read encrypted S3 data"* → check **execution role** S3 permissions **and KMS key policy**
> *"Least-privilege roles for data scientists with minimal IAM expertise"* → **SageMaker Role Manager**
> *"Who deleted the production endpoint?"* → **CloudTrail**
> *"Continuously check that all endpoints use encryption"* → **AWS Config rules**
> *"Scan inference container images for vulnerabilities in the pipeline"* → **Amazon Inspector** (ECR scanning)
> *"Find hard-coded secrets in training code"* → **CodeGuru Security**
> *"Production app calls Bedrock; avoid long-lived credentials"* → **IAM role** (or short-term API key), not long-term keys
> *"Encrypt traffic between nodes during distributed training"* → **inter-container traffic encryption**
> *"Enforce that no one creates notebooks with direct internet access"* → **IAM condition key / SCP** + Config rule

## Pocket card

| Keyword | Answer |
|---|---|
| Permissions of a job/endpoint | Execution role |
| Pass a role to SageMaker AI | iam:PassRole |
| Persona-based least privilege | SageMaker Role Manager |
| Force VPC / isolation / KMS at creation | IAM condition keys / SCPs |
| Who did what | CloudTrail |
| Configuration compliance | AWS Config |
| Prompt/response record | Bedrock invocation logging |
| Code vulnerabilities and secrets | CodeGuru Security |
| Image CVEs | Amazon Inspector |
| Store app secrets | Secrets Manager |
| Keys for data and volumes | KMS (check key policy) |
| Production Bedrock access | IAM role or short-term API key |
| Prompt injection | Guardrails prompt attack filter |

## Self-check

1. A job fails with AccessDenied on an SSE-KMS object. Name both places to check.
2. Why does the caller need `iam:PassRole`?
3. Which service scans container images, and which scans source code?

Reviewed: 2026-11-12. Sources: [SageMaker AI security](https://docs.aws.amazon.com/sagemaker/latest/dg/security.html), [SageMaker Role Manager](https://docs.aws.amazon.com/sagemaker/latest/dg/role-manager.html), [Bedrock API keys](https://docs.aws.amazon.com/bedrock/latest/userguide/api-keys.html), [Inspector ECR scanning](https://docs.aws.amazon.com/inspector/latest/user/scanning-ecr.html).
