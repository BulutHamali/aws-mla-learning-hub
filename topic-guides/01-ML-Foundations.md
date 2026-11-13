# Section 01: ML Foundations

## The idea

Think of training a model like teaching a new hire to sort mail. You show them thousands of envelopes that are already sorted (the **training data**), they figure out the pattern (the **model**), and then you test them on envelopes they have never seen (the **test set**). If they only memorized the exact envelopes you showed them, they fail on new mail (**overfitting**). If they only learned "big envelopes go left," they fail too (**underfitting**).

The exam does not ask you to derive gradient descent. It asks you to recognize **what kind of problem** a scenario describes, **what is going wrong** when a model misbehaves, and **which AWS tool** handles each stage of the lifecycle.

## Core concepts

### Problem types

| Problem | Output | Example | Typical AWS starting point |
|---|---|---|---|
| Binary classification | One of two classes | Fraud / not fraud | XGBoost, Linear Learner |
| Multiclass classification | One of many classes | Product category | XGBoost, Image Classification |
| Regression | A number | House price, demand | XGBoost, Linear Learner |
| Time-series forecasting | Future values over time | Next 30 days of sales | DeepAR, AutoGluon |
| Clustering | Groups with no labels | Customer segments | K-Means |
| Anomaly detection | Unusual records | Odd sensor readings | Random Cut Forest |
| Recommendation | Ranked items for a user | "You may also like" | Amazon Personalize, Factorization Machines |
| Dimensionality reduction | Fewer columns | Compress 500 features to 20 | PCA |
| NLP / text | Labels, entities, embeddings | Sentiment, topic | Amazon Comprehend, BlazingText |
| Generative AI | New text, images, code | Summaries, chat answers | Amazon Bedrock, JumpStart |

**Supervised** learning has labels (classification, regression). **Unsupervised** has none (clustering, PCA, anomaly detection). **Reinforcement learning** learns from rewards. **Self-supervised** pre-training (predict the next token) is how foundation models are built.

### Bias and variance

| Symptom | Diagnosis | Fixes |
|---|---|---|
| Training error low, validation error high | **Overfitting** (high variance) | More data, regularization (L1/L2, dropout), simpler model, early stopping, feature selection, data augmentation |
| Training error high, validation error high | **Underfitting** (high bias) | More features, more complex model, less regularization, train longer |
| Both low and close together | Good fit | Ship it, then monitor for drift |

**THE trap:** "Model performs well on training data but poorly in production." That is overfitting or drift. **Adding more regularization helps overfitting and hurts underfitting**. Read which one the scenario describes before choosing.

### The ML lifecycle on AWS

| Stage | What happens | Key AWS services |
|---|---|---|
| Frame the problem | Define the business metric and ML metric | (thinking, not tooling) |
| Collect and store | Ingest raw data | S3, Kinesis, Glue, DataSync |
| Prepare | Clean, transform, label, engineer features | Glue, DataBrew, Data Wrangler, Ground Truth, Feature Store |
| Train | Fit the model, tune hyperparameters | SageMaker AI training jobs, AMT, Bedrock customization |
| Evaluate | Measure, explain, compare | SageMaker Clarify, MLflow, Bedrock evaluations |
| Deploy | Serve predictions | SageMaker AI endpoints, batch transform, Bedrock |
| Monitor | Watch quality, drift, cost | Model Monitor, CloudWatch |
| Retrain | Close the loop | SageMaker Pipelines, EventBridge |

### Data splits

- **Training set:** fits the model.
- **Validation set:** tunes hyperparameters and picks a model.
- **Test set:** final, untouched score.
- **Shuffle** before splitting unless the data is a time series. For time series, split by time (train on past, test on future) or you leak the future into training.
- **Stratified** splits keep class ratios equal across sets, which matters for imbalanced data.
- **K-fold cross-validation** rotates which slice is the validation set. Useful when data is small.

**THE trap:** "Random split of time-series data gives great validation scores but poor production results." The fix is a **time-based split**, not a new algorithm.

### Data leakage

Leakage is when the model sees information during training that it will not have at prediction time. Classic examples: a feature computed after the outcome ("refund issued" when predicting fraud), normalizing using statistics from the whole dataset including the test set, or duplicate rows across train and test. The tell-tale sign is a validation score that is **too good to be true**.

## Question patterns

> *"Accuracy is 99% on training data and 70% on validation data"* → **overfitting**: regularization, more data, early stopping, simpler model
> *"Accuracy is 60% on both training and validation data"* → **underfitting**: more features, more complex model, less regularization
> *"Group customers into segments; there are no labels"* → **unsupervised clustering** (K-Means)
> *"Predict next quarter's demand for 10,000 products"* → **time-series forecasting** (DeepAR or AutoGluon-TimeSeries)
> *"Validation AUC is 0.999 on a hard problem"* → suspect **data leakage** before celebrating
> *"Detect unusual transactions without labeled fraud examples"* → **anomaly detection** (Random Cut Forest)

## Pocket card

| Keyword | Answer |
|---|---|
| Low train error, high validation error | Overfitting → regularize, more data, early stop |
| High train and validation error | Underfitting → more capacity, less regularization |
| No labels, find groups | Clustering (K-Means) |
| No labels, find outliers | Anomaly detection (Random Cut Forest) |
| Predict a number | Regression |
| Predict a category | Classification |
| Time-ordered data split | Split by time, never random |
| Imbalanced classes in splits | Stratified split |
| Too-good validation score | Data leakage |
| Small dataset, reliable estimate | K-fold cross-validation |

## Self-check

1. Explain overfitting to a non-technical manager in two sentences.
2. Name three ways data leakage enters a pipeline.
3. Why does shuffling time-series data before splitting give misleading results?

Reviewed: 2026-11-12. Sources: [SageMaker AI built-in algorithms by problem type](https://docs.aws.amazon.com/sagemaker/latest/dg/algos.html), [ML lifecycle in the Well-Architected Machine Learning Lens](https://docs.aws.amazon.com/wellarchitected/latest/machine-learning-lens/machine-learning-lens.html).
