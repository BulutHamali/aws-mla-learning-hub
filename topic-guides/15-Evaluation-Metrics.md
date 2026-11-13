# Section 15: Evaluation Metrics

## The idea

A smoke detector can fail two ways: it beeps when there is no fire (a **false positive**, annoying) or stays silent during a fire (a **false negative**, deadly). Which mistake matters more decides how you tune it. Every classification metric is just a different way of counting these two mistakes. The exam almost always gives you the business cost of each mistake and asks you to pick the matching metric.

## Core concepts

### The confusion matrix

| | Predicted positive | Predicted negative |
|---|---|---|
| **Actually positive** | True Positive (TP) | False Negative (FN) |
| **Actually negative** | False Positive (FP) | True Negative (TN) |

### Classification metrics

| Metric | Formula | Answers | Prioritize when |
|---|---|---|---|
| **Accuracy** | (TP + TN) / all | How often is it right? | Classes are balanced and errors cost the same |
| **Precision** | TP / (TP + FP) | When it says "positive," how often is it right? | **False positives are expensive** (spam filter deleting real email, wrongly flagging a customer) |
| **Recall (sensitivity, TPR)** | TP / (TP + FN) | Of all real positives, how many did it catch? | **False negatives are expensive** (cancer screening, fraud, safety) |
| **Specificity (TNR)** | TN / (TN + FP) | Of all real negatives, how many were cleared? | Clearing negatives correctly matters |
| **F1 score** | 2 × P × R / (P + R) | Balance of precision and recall | Imbalanced data, both errors matter |
| **ROC AUC** | Area under TPR vs FPR curve | How well does it rank positives above negatives across all thresholds? | Threshold-independent comparison; 0.5 = random, 1.0 = perfect |
| **PR AUC** | Area under precision vs recall curve | Ranking quality focused on the positive class | **Highly imbalanced** data (rare positives) |

**THE trap:** "Missing a fraudulent transaction is far more costly than reviewing a legitimate one" → optimize **recall**. "Customers are angry when legitimate transactions are blocked" → optimize **precision**.

**THE trap:** "99% accuracy on a dataset with 1% positives" means nothing. Use recall, precision, F1, or PR AUC.

### Thresholds

Most classifiers output a probability. The **threshold** (default 0.5) turns it into a class.
- **Lower the threshold** → more positives predicted → **recall up, precision down**.
- **Raise the threshold** → **precision up, recall down**.

Changing the threshold is often the cheapest fix and needs no retraining. Linear Learner can also tune its threshold for a target precision or recall.

### Regression metrics

| Metric | Meaning | Notes |
|---|---|---|
| **MAE** (mean absolute error) | Average size of errors | Same units as target; robust to outliers |
| **MSE** (mean squared error) | Average squared error | Punishes large errors heavily |
| **RMSE** | Square root of MSE | Same units as target; sensitive to outliers |
| **R²** (coefficient of determination) | Share of variance explained (1 = perfect) | Can be misleading with many features |
| **MAPE** | Average percentage error | Fails when actual values are near zero |

**THE trap:** "Large errors are especially costly" → **RMSE** (or MSE). "Errors should count equally regardless of size; there are outliers" → **MAE**.

### Baselines and comparisons

- Always compare against a **baseline**: a simple model, the current production model, or a rule ("always predict the majority class").
- Compare candidates on the **same test set**.
- For production comparisons, use **shadow testing** or **A/B testing** (see [guides 20](20-Deployment-Strategies-Scaling.md) and [24](24-Model-Monitoring.md)).
- Weigh accuracy against **training time, inference latency, and cost** (task 2.1.6).

### Other metrics you may see

- **Log loss (cross-entropy)**: penalizes confident wrong probabilities; common training objective.
- **Ranking metrics** (NDCG, MAP) for recommendations; Personalize reports precision at K and coverage.
- **GenAI metrics** (BLEU, ROUGE, BERTScore, perplexity) are in [guide 17](17-GenAI-Evaluation.md).

## Question patterns

> *"Medical screening must miss as few sick patients as possible"* → **recall**
> *"Marketing budget is limited; only contact customers very likely to convert"* → **precision**
> *"Fraud is 0.1% of data; compare models"* → **PR AUC** or **F1** (not accuracy)
> *"Compare classifiers independent of the threshold"* → **ROC AUC**
> *"Model catches too few fraud cases; retraining is not possible this week"* → **lower the threshold**
> *"House price model where big misses are very costly"* → **RMSE**
> *"Demand forecast with occasional extreme spikes; want robust error measure"* → **MAE**

## Pocket card

| Keyword | Answer |
|---|---|
| FP costly | Precision |
| FN costly | Recall |
| Balance P and R | F1 |
| Threshold-independent ranking | ROC AUC |
| Rare positive class | PR AUC / F1 |
| Balanced, equal costs | Accuracy |
| More recall, no retraining | Lower threshold |
| More precision, no retraining | Raise threshold |
| Punish big regression errors | RMSE / MSE |
| Robust to outliers | MAE |
| Variance explained | R² |
| AUC 0.5 | Random guessing |

## Self-check

1. Write the formulas for precision and recall from memory.
2. What happens to precision and recall when you lower the threshold?
3. Why is PR AUC better than ROC AUC for very rare positives?

Reviewed: 2026-11-12. Sources: [SageMaker AI model quality metrics](https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor-model-quality-metrics.html), [Linear Learner threshold tuning](https://docs.aws.amazon.com/sagemaker/latest/dg/ll_hyperparameters.html).
