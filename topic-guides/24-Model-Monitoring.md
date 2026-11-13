# Section 24: Model Monitoring

## The idea

A model is trained on a snapshot of the world, then deployed into a world that keeps moving. Customer habits change, a new product launches, a sensor gets recalibrated. The model keeps answering confidently while getting quietly worse. Monitoring compares **what production looks like now** to **what training looked like** (the baseline), and raises an alarm when they drift apart.

## Core concepts

### Types of drift

| Drift | What changed | Example |
|---|---|---|
| **Data drift (covariate shift)** | Distribution of inputs | Average order value doubles after a pricing change |
| **Concept drift** | Relationship between inputs and the target | The same behavior that used to mean "loyal" now means "about to churn" |
| **Label/prior drift** | Distribution of the target | Fraud rate jumps from 0.5% to 3% |
| **Model quality drift** | Accuracy metrics fall | Precision drops from 0.9 to 0.7 |
| **Bias drift** | Fairness metrics change for a group | Approval gap between age groups widens |
| **Feature attribution drift** | Which features drive predictions changes | A minor feature suddenly dominates |

### SageMaker Model Monitor

Prerequisite: enable **data capture** on the endpoint (or batch transform) to save requests and responses to S3.

| Monitor type | Compares | Needs ground truth labels? |
|---|---|---|
| **Data quality** | Live input statistics vs baseline statistics/constraints (missing values, types, distributions) | No |
| **Model quality** | Live predictions vs actual labels (accuracy, precision, recall, RMSE) | **Yes**: you upload ground truth and Model Monitor merges it with captured predictions |
| **Bias drift** (Clarify) | Post-training bias metrics over time vs baseline | Depends on metric |
| **Feature attribution drift** (Clarify) | SHAP-based feature importance vs baseline | No |

Workflow: **create a baseline** from training data (statistics.json, constraints.json) → **schedule** monitoring jobs (hourly, daily) → **violations** reports in S3 and metrics in **CloudWatch** → CloudWatch alarm → EventBridge → retrain or notify (see [guide 22](22-MLOps-CICD.md)).

**THE trap:** "Detect when model accuracy degrades in production" → **Model Monitor model quality** with **ground truth labels** ingested. Without labels you can only detect **data drift**, which is an early warning, not proof of lower accuracy.

**THE trap:** Model Monitor and data capture are **not supported on Serverless Inference** endpoints. If monitoring is required, use a real-time or asynchronous endpoint, or capture data yourself.

### Monitoring workflows (task 4.1.2)

- **CloudWatch** metrics for endpoints: `Invocations`, `ModelLatency`, `OverheadLatency`, `Invocation4XXErrors`, `Invocation5XXErrors`, CPU/GPU/memory utilization.
- **CloudWatch Logs** for container logs; **Logs Insights** to query them.
- Pipeline and job failures → EventBridge events (SageMaker AI job state changes) → SNS notifications.
- **CloudWatch anomaly detection** on metrics to flag unusual patterns without fixed thresholds.

### A/B testing in production (task 4.1.4)

Run **production variants** on one endpoint with **traffic weights** (for example 90/10), compare business and model metrics per variant (CloudWatch metrics are per variant), then shift weights. Shadow testing is the no-user-risk version (see [guide 20](20-Deployment-Strategies-Scaling.md)).

### Monitoring foundation models and agents (tasks 4.1.1, 4.1.5, 4.1.6)

| Need | Tool |
|---|---|
| Log every prompt and response for audit/quality | **Bedrock model invocation logging** to CloudWatch Logs and/or S3 |
| Latency, token counts, errors, throttles for Bedrock | **CloudWatch metrics** for Bedrock (`Invocations`, `InvocationLatency`, `InputTokenCount`, `OutputTokenCount`, `InvocationThrottles`) |
| End-to-end traces for GenAI apps and agents | **CloudWatch generative AI observability**, **AgentCore Observability** (OpenTelemetry-based traces of model calls, tool calls, memory) |
| Ongoing quality checks | Scheduled **Bedrock evaluations** on sampled traffic; LLM-as-a-judge scores (see [guide 17](17-GenAI-Evaluation.md)) |
| Guardrail interventions | Guardrails metrics and trace (see [guide 27](27-Responsible-AI-Guardrails.md)) |
| RAG retrieval quality | Knowledge base evaluation on a test set, retrieval logs |

Agent-specific failure modes to monitor: **tool call failures**, timeouts, loops (agent repeating steps), **truncated streaming responses**, coordination failures between agents, and runaway token use.

**THE trap:** "Need a record of all prompts and model responses for compliance" → **Bedrock model invocation logging** (CloudTrail records API calls, but not prompt/response content).

## Question patterns

> *"Alert when production input distributions differ from training data"* → **Model Monitor data quality** with a baseline
> *"Detect accuracy degradation; labels arrive a week later"* → **Model Monitor model quality** + ingest ground truth
> *"Check whether fairness for a group changes over time"* → **bias drift monitor (Clarify)**
> *"Feature importance has shifted since launch"* → **feature attribution drift monitor**
> *"Monitor requires captured requests"* → enable **data capture**
> *"Compare two models with real users and business KPIs"* → **A/B test with production variant weights**
> *"Record all prompts/responses to a Bedrock model"* → **model invocation logging**
> *"Trace why an agent's tool calls fail intermittently"* → **AgentCore Observability / CloudWatch GenAI observability**

## Pocket card

| Keyword | Answer |
|---|---|
| Input distribution changed | Data quality monitor |
| Accuracy dropped | Model quality monitor (needs labels) |
| Fairness changed | Bias drift monitor |
| Feature importance changed | Feature attribution drift monitor |
| Prerequisite | Data capture + baseline |
| Violations go to | S3 reports + CloudWatch metrics |
| Drift → action | CloudWatch alarm → EventBridge |
| Live comparison with users | A/B (variant weights) |
| Prompts and responses log | Bedrock invocation logging |
| Token counts, throttles | CloudWatch Bedrock metrics |
| Agent traces | AgentCore Observability |
| Serverless endpoint + Model Monitor | Not supported |

## Self-check

1. Which Model Monitor type needs ground truth, and why?
2. What is the difference between data drift and concept drift?
3. Where do you find prompt and response content for a Bedrock call?

Reviewed: 2026-11-12. Sources: [Model Monitor](https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor.html), [Bedrock invocation logging](https://docs.aws.amazon.com/bedrock/latest/userguide/model-invocation-logging.html), [Bedrock runtime metrics](https://docs.aws.amazon.com/bedrock/latest/userguide/monitoring-runtime-metrics.html), [AgentCore Observability](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/observability.html).
