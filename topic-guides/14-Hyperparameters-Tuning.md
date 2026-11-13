# Section 14: Hyperparameters & Tuning

## The idea

Hyperparameters are the knobs on the oven: temperature, time, rack position. The recipe (algorithm) and ingredients (data) stay the same, but the knobs decide whether the cake is raw, perfect, or burned. Hyperparameter tuning is baking many test cakes with different knob settings and keeping the best one, ideally without baking hundreds.

## Core concepts

### The fundamental knobs

| Hyperparameter | Too low | Too high |
|---|---|---|
| **Learning rate** | Training is very slow, may get stuck | Loss jumps around or **diverges** (NaN), never converges |
| **Batch size** | Noisy updates, slow per epoch, but can generalize well | Needs more memory; may generalize worse; often pair with a higher learning rate |
| **Epochs** | Underfitting | Overfitting (use early stopping) |
| **Tree depth / number of layers** | Underfitting | Overfitting |
| **Regularization (L1, L2, dropout)** | Overfitting | Underfitting |

- **Epoch** = one pass over all training data. **Step / iteration** = one batch. Steps per epoch = dataset size / batch size.
- **L1 (lasso)** pushes some weights to exactly zero, which performs **feature selection**. **L2 (ridge)** shrinks all weights smoothly. **Dropout** randomly turns off neurons during training.

**THE trap:** "Training loss oscillates wildly and does not decrease" → **lower the learning rate**. "Loss decreases very slowly" → raise it (carefully) or check data normalization.

**THE trap:** "Model has many irrelevant features" → **L1 regularization** (zeros them out).

### Convergence problems (task 2.3.5)

| Symptom | Likely cause | Fix |
|---|---|---|
| Loss is NaN or explodes | Learning rate too high, **exploding gradients**, bad input values | Lower learning rate, gradient clipping, normalize inputs, check for NaN in data |
| Loss stops changing early (deep networks) | **Vanishing gradients** | ReLU-family activations, batch normalization, residual connections, better initialization |
| Validation loss rises while training loss falls | Overfitting | Early stopping, regularization, more data |
| Loss plateaus high | Underfitting or stuck | More capacity, learning rate schedule, more features |

SageMaker Debugger has built-in rules for these (vanishing gradient, exploding tensor, loss not decreasing, overfit).

### SageMaker AI Automatic Model Tuning (AMT)

AMT runs many training jobs with different hyperparameters and keeps the best by an **objective metric** you choose (for example, maximize `validation:auc`).

| Strategy | How it searches | Use when |
|---|---|---|
| **Grid search** | Every combination of listed categorical values | Few categorical options; you want exhaustive coverage |
| **Random search** | Random combinations; jobs run fully in parallel | Many parallel jobs, quick broad exploration |
| **Bayesian optimization** (default) | Learns from previous results to pick promising next values | Best results with fewer jobs; less parallelism helps it learn |
| **Hyperband** | Starts many jobs, stops weak ones early, gives resources to strong ones | Iterative algorithms (neural networks) where early epochs predict final quality; fastest |

Useful AMT settings:
- **Ranges**: continuous, integer, categorical; use **logarithmic scaling** for values spanning orders of magnitude (learning rate 0.0001 to 0.1).
- **Max jobs and max parallel jobs**: more parallel = faster wall clock but Bayesian learns less between rounds.
- **Early stopping** of underperforming training jobs.
- **Warm start**: reuse results from a previous tuning job (identical data and algorithm, or transfer learning to a new setting).

**THE trap:** "Tuning job is too slow and expensive with Bayesian search for a deep learning model" → **Hyperband** (or enable early stopping). "Learning rate range 0.0001–1.0" → **logarithmic scaling**.

### Combining models (task 2.2.6)

- **Bagging** (random forest): many models on bootstrap samples, averaged; reduces variance.
- **Boosting** (XGBoost): models trained in sequence, each fixing the previous one's errors; reduces bias.
- **Stacking**: a meta-model learns how to combine base models (AutoGluon does this).
- Ensembles improve accuracy but cost more at inference.

### Reducing model size

Pruning, quantization (FP32 → INT8), distillation, and compilation with **SageMaker Neo** shrink models for cheaper, faster inference and edge devices.

## Question patterns

> *"Loss becomes NaN after a few iterations"* → **lower learning rate**, gradient clipping, check data
> *"Validation loss increases after epoch 10 while training loss keeps falling"* → **early stopping** at around epoch 10
> *"Find good hyperparameters with the fewest training jobs"* → **Bayesian optimization**
> *"Tune a neural network fast, stopping poor configurations early"* → **Hyperband**
> *"Run 100 tuning jobs fully in parallel"* → **random search**
> *"Previous tuning job exists; continue from its results"* → **warm start**
> *"Many irrelevant features; want a sparse model"* → **L1 regularization**
> *"Deep network's early layers stop learning"* → **vanishing gradients**: ReLU, batch norm, residual connections

## Pocket card

| Keyword | Answer |
|---|---|
| Loss oscillates / NaN | Lower learning rate |
| Very slow convergence | Raise learning rate carefully / normalize inputs |
| Validation loss rising | Early stopping |
| Feature selection via regularization | L1 |
| Smooth weight shrinkage | L2 |
| Neural network overfitting | Dropout |
| Fewest jobs, smart search | Bayesian (AMT default) |
| Fast, stop weak jobs early | Hyperband |
| Fully parallel exploration | Random search |
| Exhaustive categorical options | Grid search |
| Range across orders of magnitude | Log scaling |
| Reuse prior tuning | Warm start |
| Vanishing gradients | ReLU, batch norm, residuals |
| Shrink model for edge | Quantization, pruning, Neo |

## Self-check

1. Explain the difference between an epoch and a step.
2. Why does Bayesian optimization benefit from fewer parallel jobs?
3. What does L1 do that L2 does not?

Reviewed: 2026-11-12. Sources: [Automatic model tuning](https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning.html), [Tuning strategies](https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-how-it-works.html), [Debugger built-in rules](https://docs.aws.amazon.com/sagemaker/latest/dg/debugger-built-in-rules.html).
