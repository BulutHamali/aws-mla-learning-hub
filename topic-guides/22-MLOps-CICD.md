# Section 22: MLOps & CI/CD

## The idea

A model is not a one-time deliverable. Data changes, the world changes, and the model slowly gets worse. MLOps is the assembly line that keeps rebuilding it safely: new data arrives → the pipeline retrains → tests check quality → a human or rule approves → the new model deploys gradually → monitoring watches it → and the loop starts again. CI/CD for ML is ordinary software CI/CD plus **data, model artifacts, and approval gates**.

## Core concepts

### The two pipelines

| Pipeline | Purpose | AWS tools |
|---|---|---|
| **Model build (training) pipeline** | Data processing → training → evaluation → conditional registration | **SageMaker Pipelines** (steps: Processing, Training, Tuning, Model, Condition, RegisterModel, Transform, Lambda, Fail, ClarifyCheck/QualityCheck) |
| **Model deploy pipeline** | Deploy approved model to staging → test → production | **AWS CodePipeline** + **CodeBuild** (+ CloudFormation/CDK), or SageMaker AI Projects templates |

**SageMaker AI Projects** provide ready-made MLOps templates that wire SageMaker Pipelines, Model Registry, CodePipeline, and a Git repository together (provisioned through Service Catalog).

### SageMaker Pipelines essentials

- Pipelines are a **DAG** of steps defined in the Python SDK (or JSON).
- **Parameters** let one pipeline definition run with different inputs.
- **Condition step**: register the model only if, for example, `AUC ≥ 0.85`.
- **Step caching** skips steps whose inputs haven't changed.
- **Lineage tracking** records which data and code produced each artifact.
- Serverless orchestration: you pay for the steps' compute, not for the orchestrator.

**THE trap:** "Automate preprocessing, training, evaluation, and registration of a model only if it beats a threshold, with the least operational overhead" → **SageMaker Pipelines with a Condition step and RegisterModel**.

### Other orchestrators (task 3.1.2)

| Orchestrator | Use when |
|---|---|
| **SageMaker Pipelines** | ML-native workflows on SageMaker AI |
| **AWS Step Functions** | Workflows spanning many AWS services, with retries and human approval via callbacks; has SageMaker AI and Bedrock integrations |
| **Amazon MWAA** (Managed Workflows for Apache Airflow) | Team already uses Airflow DAGs, complex data engineering dependencies |
| **Amazon EventBridge** | Event-driven triggers and schedules, not a multi-step orchestrator on its own |

### CI/CD services (task 3.3.2)

| Service | Role |
|---|---|
| **AWS CodeCommit / GitHub / GitLab / Bitbucket** | Source repository; third-party repos connect through **AWS CodeConnections** |
| **AWS CodeBuild** | Runs builds and tests: unit tests, container builds, linting, model tests; defined in `buildspec.yml` |
| **AWS CodeDeploy** | Deploys to EC2, Lambda, ECS with canary/linear/blue-green and rollback |
| **AWS CodePipeline** | Orchestrates source → build → test → approval → deploy stages; supports **manual approval actions** |

Troubleshooting hints: CodeBuild failures usually show in the build logs (missing IAM permissions, missing dependencies, buildspec errors); CodePipeline stage failures often trace to the artifact bucket's KMS key or role permissions.

### Git workflows and testing (tasks 3.3.4, 3.3.9)

- **Gitflow** (long-lived develop/release branches) vs **GitHub Flow / trunk-based** (short-lived feature branches merged to main).
- Automated tests in ML CI: code unit tests, data validation tests, model performance tests against a baseline, bias checks, endpoint smoke tests, load tests, and for GenAI, **prompt regression tests** against a fixed evaluation set.

### Retraining triggers (task 3.3.5)

| Trigger | Mechanism |
|---|---|
| **Schedule** (weekly) | EventBridge Scheduler → start SageMaker Pipeline |
| **New data arrives** | S3 event → EventBridge → start pipeline |
| **Drift detected** | Model Monitor violation → CloudWatch alarm → EventBridge → start pipeline |
| **Code change** | Git commit → CodePipeline → build pipeline |
| **Model approved** | Model Registry status change event → EventBridge → deploy pipeline |

**THE trap:** "Retrain automatically when Model Monitor detects data drift" → **CloudWatch alarm on the Model Monitor metric → EventBridge rule → SageMaker Pipelines execution**. A Lambda polling S3 is the high-overhead distractor.

**THE trap:** "Deploy automatically when a data scientist approves a model in the registry" → **EventBridge rule on Model Registry approval status change → CodePipeline / Lambda deploy**.

### Versioning (task 3.3.6, 3.3.7, 3.3.10)

- **Models**: SageMaker Model Registry or MLflow model registry (see [guide 18](18-Experiments-Explainability-Registry.md)).
- **Prompts**: Bedrock Prompt Management versions.
- **Fine-tuned FMs**: version custom models and their training data; automate deployment and evaluation the same way.
- **Data**: S3 versioning, Feature Store offline snapshots.
- **Infrastructure**: CloudFormation/CDK in Git.

## Question patterns

> *"Orchestrate preprocessing → training → evaluation → conditional registration"* → **SageMaker Pipelines**
> *"Existing Airflow DAGs must orchestrate ML jobs"* → **Amazon MWAA**
> *"Require a human to approve before production deployment"* → **Model Registry approval** or **CodePipeline manual approval action**
> *"Retrain when drift is detected"* → **Model Monitor → CloudWatch alarm → EventBridge → Pipelines**
> *"Retrain every Sunday"* → **EventBridge Scheduler → Pipelines**
> *"Build and test the inference container on every commit"* → **CodePipeline + CodeBuild**
> *"Connect a GitHub repository to CodePipeline"* → **AWS CodeConnections**
> *"Ready-made MLOps template with repos, pipelines, and registry"* → **SageMaker AI Projects**

## Pocket card

| Keyword | Answer |
|---|---|
| ML DAG on SageMaker AI | SageMaker Pipelines |
| Register only if metric passes | Condition step |
| Skip unchanged steps | Step caching |
| Cross-service workflow with callbacks | Step Functions |
| Airflow | MWAA |
| Event or schedule trigger | EventBridge |
| Source → build → deploy stages | CodePipeline |
| Run tests / build images | CodeBuild |
| Canary deploy to Lambda/ECS | CodeDeploy |
| GitHub/GitLab connection | CodeConnections |
| Drift → retrain | Model Monitor → alarm → EventBridge → Pipelines |
| Approval → deploy | Registry status change → EventBridge |
| MLOps templates | SageMaker AI Projects |

## Self-check

1. Draw the two-pipeline MLOps pattern and where the Model Registry sits.
2. Which service turns a Model Monitor violation into a pipeline run?
3. When would you choose Step Functions over SageMaker Pipelines?

Reviewed: 2026-11-12. Sources: [SageMaker Pipelines](https://docs.aws.amazon.com/sagemaker/latest/dg/pipelines.html), [SageMaker AI Projects](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-projects.html), [CodePipeline](https://docs.aws.amazon.com/codepipeline/latest/userguide/welcome.html).
