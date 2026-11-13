# Section 20: Deployment Strategies & Scaling

## The idea

Replacing a production model is like changing the engine of a plane in flight. You don't swap everything at once and hope. You test the new engine alongside the old one (**shadow**), let it carry a small share of the load (**canary**), increase gradually (**linear**), and keep the old engine ready to take over the instant something goes wrong (**rollback**). Then you size the engine to the passengers: **auto scaling** adds capacity when traffic rises and removes it when it falls.

## Core concepts

### Deployment guardrails on SageMaker AI endpoints

SageMaker AI updates endpoints with **blue/green deployments**: the new fleet (green) is created next to the old one (blue), traffic shifts, and the old fleet is kept during a **baking period** for fast rollback.

| Traffic-shifting mode | How traffic moves | Use when |
|---|---|---|
| **All at once** | 100% shifts to green, then bake | Lowest complexity, fastest |
| **Canary** | A small slice (say 10%) shifts first, bake, then the rest | Limit blast radius with a quick test |
| **Linear** | Shift in equal steps (say 20% every 10 minutes) | Gradual ramp with checks at each step |
| **Rolling** (a separate deployment option, not blue/green) | Replace capacity in batches on the existing fleet | Large GPU fleets where you can't afford to double capacity during the update |

**Auto-rollback**: attach **CloudWatch alarms** (error rate, latency, a model-quality metric). If an alarm fires during the shift or baking period, SageMaker AI rolls traffic back to blue automatically.

**THE trap:** "Deploy a new model version, roll back automatically if 5xx errors rise, minimal custom code" → **blue/green with canary or linear traffic shifting + CloudWatch alarm auto-rollback**.

### Testing a new model with live traffic

| Approach | Users see new model? | Use when |
|---|---|---|
| **Shadow testing** (shadow variant) | **No**: a copy of the request goes to the new model; responses are logged, not returned | Validate latency, errors, and predictions on real traffic with **zero user risk** |
| **A/B testing** (production variants with weights) | **Yes**, for a share of users | Measure business impact (conversion, revenue) between models |
| **Canary deployment** | Yes, briefly, for a slice | Safety rollout, not an experiment |

You can also target a specific variant per request with the `TargetVariant` header.

**THE trap:** "Compare a new model on production traffic without affecting any customer responses" → **shadow testing**. "Measure which model drives more purchases" → **A/B testing**.

### Endpoint auto scaling (tasks 3.2.1, 3.2.6)

SageMaker AI endpoints use **Application Auto Scaling** on the variant's instance count (or on inference component copies).

| Policy | How it works | Use when |
|---|---|---|
| **Target tracking** | Keep a metric at a target, for example `SageMakerVariantInvocationsPerInstance` = 1,000 per minute | Default, simplest |
| **Step scaling** | Add/remove capacity in steps by alarm thresholds | Fine-grained control |
| **Scheduled scaling** | Change capacity at known times | Predictable daily or weekly peaks |
| **Scale to zero** | Asynchronous endpoints and inference components can scale to 0 | Idle periods |

Choosing the metric:
- **InvocationsPerInstance**: most common for real-time.
- **CPUUtilization / GPUUtilization / memory**: when per-request cost varies a lot.
- **ConcurrentRequestsPerModel** (high-resolution metric for faster scaling, especially for LLMs).
- **ApproximateBacklogSizePerInstance**: asynchronous endpoints.
- **Cooldown periods** stop thrashing; set scale-in cooldown longer than scale-out.

**THE trap:** Load-test to find the max invocations an instance handles, then set the target below that. **Inference Recommender** runs these load tests for you and suggests instance types and counts (see [guide 25](25-Cost-Performance.md)).

### Provisioned vs on-demand capacity (task 3.2.1)

- Steady, predictable load → provisioned instances (plus Savings Plans).
- Spiky or unknown load → auto scaling, serverless, or asynchronous with scale to zero.
- For Bedrock → on-demand tokens vs Provisioned Throughput (see [guide 16](16-Bedrock-Foundation-Models.md)).
- GPU-heavy FM serving → plan for limited GPU availability: capacity reservations, multiple instance types, and inference components to pack models (task 3.2.10).

### Rollback beyond endpoints

- Model Registry keeps previous approved versions; redeploying an older version is a rollback.
- CodeDeploy (for Lambda or ECS hosted models) supports canary/linear with alarm rollback.
- Keep infrastructure as code so the previous configuration can be re-applied (see [guide 21](21-Containers-IaC-VPC.md)).

## Question patterns

> *"Shift 10% of traffic to the new model, then the rest after 15 minutes if healthy"* → **canary traffic shifting**
> *"Shift traffic 25% at a time with checks between steps"* → **linear traffic shifting**
> *"Automatically revert if latency alarm fires during deployment"* → **auto-rollback with CloudWatch alarms**
> *"Evaluate new model on live requests, users only see current model's responses"* → **shadow variant**
> *"Split users 50/50 to compare conversion"* → **A/B production variants**
> *"Endpoint overloaded at 9 AM every weekday"* → **scheduled scaling** (plus target tracking)
> *"Scale real-time endpoint by request volume"* → target tracking on **InvocationsPerInstance**
> *"Asynchronous endpoint should cost nothing overnight"* → scale to zero on **backlog size**

## Pocket card

| Keyword | Answer |
|---|---|
| New fleet beside old, fast rollback | Blue/green |
| Small slice first | Canary |
| Equal steps | Linear |
| Batches, avoid doubling GPUs | Rolling |
| Revert on alarm | Auto-rollback (CloudWatch alarms) |
| Live traffic, no user impact | Shadow testing |
| Business impact comparison | A/B testing (variant weights) |
| Route request to a variant | TargetVariant |
| Default scaling metric | InvocationsPerInstance |
| Async scaling metric | ApproximateBacklogSizePerInstance |
| Known daily peaks | Scheduled scaling |
| Find right instance and count | Inference Recommender |

## Self-check

1. What is the baking period for?
2. Explain shadow testing vs A/B testing in one sentence each.
3. Which metric would you scale an asynchronous endpoint on, and why?

Reviewed: 2026-11-12. Sources: [Deployment guardrails](https://docs.aws.amazon.com/sagemaker/latest/dg/deployment-guardrails.html), [Shadow tests](https://docs.aws.amazon.com/sagemaker/latest/dg/shadow-tests.html), [Endpoint auto scaling](https://docs.aws.amazon.com/sagemaker/latest/dg/endpoint-auto-scaling.html).
