# Section 18: Experiments, Explainability & Model Registry

## The idea

A lab scientist keeps a notebook: what was tried, with which settings, and what happened. Without it, nobody can repeat the result or explain why version 7 was chosen. In ML, three tools play that role. **MLflow** is the lab notebook (runs, parameters, metrics). **Clarify** and **Debugger** explain why a model behaves the way it does. **Model Registry** is the catalog of approved models, each with a version and an approval stamp.

## Core concepts

### Reproducible experiments (task 2.3.1)

| Tool | What it does |
|---|---|
| **MLflow on SageMaker AI** (managed MLflow tracking) | Log parameters, metrics, artifacts, and models for each run; compare runs; register models; integrates with SageMaker Model Registry |
| **SageMaker Experiments** (legacy Studio Classic feature) | Older experiment tracking; MLflow is now the recommended path |
| **Bedrock Prompt Management** | Versions prompts and their settings so GenAI experiments are repeatable |
| **Bedrock evaluations** | Repeatable comparisons of models and prompts (see [guide 17](17-GenAI-Evaluation.md)) |

Reproducibility also needs: versioned data (S3 versioning, Feature Store offline snapshots), pinned container images, fixed random seeds, and code in Git.

### Explaining model outputs (task 2.3.4)

**SageMaker Clarify** explains predictions using **SHAP** (Shapley values):
- **Global explanations**: which features matter most overall.
- **Local explanations**: why this one prediction came out this way.
- **Partial dependence plots**: how a prediction changes as one feature changes.
- Supports tabular, text (token importance), and image (heat maps) explanations.
- Can run on a processing job, during model monitoring (feature attribution drift), or for online explanations on an endpoint.

Clarify also computes **bias** metrics (see [guide 07](07-Data-Quality-Labeling-Bias.md)) and offers **FM evaluations** for text models.

**THE trap:** "Regulator asks why a specific applicant was denied" → **Clarify local SHAP explanation** for that prediction. "Which features drive the model overall?" → global feature importance.

### Debugging training (task 2.3.5)

**SageMaker Debugger**:
- **Built-in rules** watch tensors during training: vanishing gradient, exploding tensor, overfit, overtraining, loss not decreasing, class imbalance.
- **Profiler** reports system bottlenecks: low GPU utilization, CPU bottleneck, I/O wait.
- Rules can trigger actions (for example, stop the training job, or send a notification through EventBridge and SNS).

**THE trap:** "Stop training automatically when loss stops decreasing, to save cost" → **Debugger rule with a stop-training action** (or early stopping in the algorithm/AMT).

### SageMaker Model Registry (task 3.3.6)

| Concept | Meaning |
|---|---|
| **Model package group** | All versions of one model (for example, "churn-model") |
| **Model package (version)** | One trained model: artifact location, container image, metrics, lineage |
| **Approval status** | `PendingManualApproval`, `Approved`, `Rejected` |
| **Model cards** | Documentation of intended use, risk rating, evaluation results |
| **Lineage tracking** | Links data, training jobs, and endpoints for audits |

The registry is the handoff between training and deployment. A common pattern: the pipeline registers a model as `PendingManualApproval` → a reviewer approves → an **EventBridge** rule detects the status change → **CodePipeline** or a Lambda deploys it (see [guide 22](22-MLOps-CICD.md)).

**THE trap:** "Auditors need to know which data and code produced the model running in production" → **Model Registry + lineage tracking** (and model cards for documentation).

### Comparing in production

- **Shadow variants**: copy live traffic to a new model, log its predictions, return only production results to users (see [guide 20](20-Deployment-Strategies-Scaling.md)).
- **A/B testing** with production variants and traffic weights (see [guide 24](24-Model-Monitoring.md)).

## Question patterns

> *"Track hyperparameters and metrics across hundreds of training runs and compare them"* → **MLflow on SageMaker AI**
> *"Explain which features influenced one loan decision"* → **Clarify SHAP (local)**
> *"Training GPU utilization is low; find the bottleneck"* → **Debugger profiler**
> *"Automatically stop a job when gradients vanish"* → **Debugger built-in rule + action**
> *"Keep versions of approved models and require sign-off before deployment"* → **Model Registry with approval status**
> *"Document intended use and risk of a model for governance"* → **SageMaker Model Cards**
> *"Version prompts used in GenAI experiments"* → **Bedrock Prompt Management**

## Pocket card

| Keyword | Answer |
|---|---|
| Track runs, params, metrics | MLflow on SageMaker AI |
| Feature importance / single prediction why | Clarify SHAP |
| Bias metrics | Clarify |
| Training tensor problems | Debugger rules |
| Hardware bottleneck in training | Debugger profiler |
| Model versions + approval | Model Registry |
| Model documentation | Model Cards |
| Data → model → endpoint audit trail | Lineage tracking |
| Prompt versions | Bedrock Prompt Management |
| Approval triggers deployment | EventBridge on registry status change |

## Self-check

1. What is the difference between a global and a local explanation?
2. What three approval statuses does Model Registry use?
3. Name two things Debugger can detect that CloudWatch metrics alone would not.

Reviewed: 2026-11-12. Sources: [MLflow on SageMaker AI](https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow.html), [Clarify explainability](https://docs.aws.amazon.com/sagemaker/latest/dg/clarify-model-explainability.html), [Debugger](https://docs.aws.amazon.com/sagemaker/latest/dg/train-debugger.html), [Model Registry](https://docs.aws.amazon.com/sagemaker/latest/dg/model-registry.html).
