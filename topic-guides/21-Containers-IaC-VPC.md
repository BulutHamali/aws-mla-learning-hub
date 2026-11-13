# Section 21: Containers, Infrastructure as Code & VPC

## The idea

A container is a lunchbox: your model, code, and libraries packed so they taste the same wherever you open them. **Amazon ECR** is the fridge where lunchboxes are stored. **Infrastructure as code** (CloudFormation, CDK) is the written recipe for the whole kitchen, so you can rebuild it exactly, in any Region, at any time. The **VPC** is the building's walls and locked doors: it decides who can reach the kitchen and whether the kitchen can reach the street.

## Core concepts

### Containers for ML (task 3.2.3)

| Option | Effort | Use when |
|---|---|---|
| **AWS Deep Learning Containers / SageMaker AI framework containers** | Lowest | Supported framework (PyTorch, TensorFlow, Hugging Face, XGBoost, scikit-learn) |
| **Extend a prebuilt container** | Low | Need extra Python packages or system libraries |
| **Bring your own container (BYOC)** | Highest | Unsupported framework or language, full control |

BYOC contract on SageMaker AI:
- **Training**: image runs `train`; reads `/opt/ml/input`, writes the model to `/opt/ml/model`.
- **Inference**: image runs `serve`; web server listens on **port 8080** and answers **`/invocations`** and **`/ping`** (health check).
- Images are stored in **Amazon ECR**; the SageMaker AI execution role needs permission to pull them.
- **Amazon Inspector** scans ECR images for vulnerabilities (see [guide 26](26-Security.md)).
- **AWS CodeArtifact** hosts private package repositories (pip, npm) so builds don't need direct internet access.

**THE trap:** "Custom inference container fails health checks" → make sure it responds to **`GET /ping`** with HTTP 200 on port 8080, and loads the model within the startup timeout.

### Infrastructure as code (task 3.2.2)

| Tool | What it is | Trade-off |
|---|---|---|
| **AWS CloudFormation** | Declarative JSON/YAML templates; stacks, change sets, drift detection | Verbose but explicit; the engine underneath CDK |
| **AWS CDK** | Write infrastructure in Python/TypeScript and synthesize CloudFormation | Loops, functions, reusable constructs; requires a programming language |
| **SageMaker Python SDK / Boto3 / AWS CLI** | Programmatic deployment of training jobs and endpoints | Great for pipelines and notebooks; not a full IaC state manager |
| **AWS Service Catalog** | Pre-approved product templates (for example, SageMaker AI Projects MLOps templates) | Governance and self-service |

Stacks can share values with **exports/imports** or nested stacks, so a network stack can hand subnet IDs to an ML stack ("integrated communication between stacks," task 3.2.2).

**THE trap:** "Deploy the same endpoint configuration repeatably to dev, test, and prod accounts" → **CloudFormation or CDK** (possibly with StackSets), not manual console clicks or ad hoc scripts.

### SageMaker AI in a VPC (task 3.2.4)

By default, SageMaker AI training and hosting containers run in AWS-managed networks with internet access. For private workloads:

| Setting | Effect |
|---|---|
| **VPC config** (subnets + security groups) on training jobs, processing jobs, models/endpoints | Containers get ENIs in **your private subnets**, so they can reach private resources (RDS, internal APIs) |
| **VPC endpoints (AWS PrivateLink)** | Reach S3 (gateway endpoint), SageMaker API and Runtime, ECR, CloudWatch, STS, KMS (interface endpoints) **without internet** |
| **Network isolation** (`EnableNetworkIsolation`) | Container gets **no outbound network access at all**, not even to S3; SageMaker AI moves data in and out for it |
| **Studio domain in VPC-only mode** | Studio traffic goes through your VPC instead of the public internet |
| **Inter-container traffic encryption** | Encrypts traffic between instances in distributed training |

**THE trap:** "Training job in private subnet with no NAT gateway fails to read S3" → add an **S3 gateway VPC endpoint** (and interface endpoints for ECR, CloudWatch Logs, etc.). Security group rules must also allow the traffic.

**THE trap:** "Ensure the training container cannot send data anywhere, even if the code is malicious" → **network isolation**.

Note: Serverless Inference does not support VPC configuration (see [guide 19](19-Inference-Options.md)).

### Calling endpoints from outside

- Clients call `InvokeEndpoint` on the SageMaker AI Runtime API with SigV4-signed IAM credentials.
- To expose a public REST API: **API Gateway → (Lambda) → SageMaker AI endpoint**, adding auth, throttling, and request mapping.

## Question patterns

> *"Add one Python library to the AWS PyTorch container"* → **extend the prebuilt container**
> *"Model written in R with custom system packages"* → **BYOC** in ECR
> *"Repeatable, version-controlled deployment of an endpoint across accounts"* → **CloudFormation / CDK**
> *"Training data must not traverse the internet"* → **VPC config + S3 gateway endpoint** (+ interface endpoints)
> *"Container must have no network access whatsoever"* → **network isolation**
> *"Expose the model to a mobile app with auth and throttling"* → **API Gateway** in front of the endpoint
> *"Private PyPI mirror for builds in an isolated network"* → **CodeArtifact**

## Pocket card

| Keyword | Answer |
|---|---|
| Supported framework, least effort | Prebuilt framework container |
| A few extra libraries | Extend prebuilt container |
| Unsupported framework | BYOC |
| Container registry | Amazon ECR |
| Inference container contract | Port 8080, /invocations, /ping |
| Declarative templates | CloudFormation |
| IaC in Python/TypeScript | CDK |
| Approved self-service templates | Service Catalog / SageMaker AI Projects |
| Reach private resources | VPC config (subnets + SGs) |
| S3 without internet | S3 gateway endpoint |
| SageMaker/ECR/KMS without internet | Interface endpoints (PrivateLink) |
| No outbound access at all | Network isolation |
| Encrypt distributed training traffic | Inter-container traffic encryption |
| Public API with auth/throttling | API Gateway |

## Self-check

1. What two HTTP routes must a custom inference container implement?
2. What is the difference between VPC mode and network isolation?
3. Why would you choose CDK over raw CloudFormation?

Reviewed: 2026-11-12. Sources: [Custom inference containers](https://docs.aws.amazon.com/sagemaker/latest/dg/your-algorithms-inference-code.html), [Give SageMaker AI access to resources in your VPC](https://docs.aws.amazon.com/sagemaker/latest/dg/infrastructure-give-access.html), [Network isolation](https://docs.aws.amazon.com/sagemaker/latest/dg/mkt-algo-model-internet-free.html).
