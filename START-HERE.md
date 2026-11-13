# Start Here

[Home](README.md) · [Exam map](EXAM-MAP.md) · [Study plan](learning-paths/6-week-plan.md)

## Who this exam is for

AWS describes the target candidate as someone with about a year of hands-on experience with SageMaker AI, Amazon Bedrock, and related services, in a role such as ML engineer, MLOps engineer, LLMOps engineer, data engineer, or data scientist. You do not need to derive algorithms by hand. You do need to pick the right service, training setup, deployment option, monitor, and security control for a stated requirement.

## Choose a starting point

If you already train and deploy models on AWS, take the [diagnostic](practice/diagnostic.md). If you are new, first make sure you can explain these in your own words: a feature, a label, a training set versus a test set, overfitting, an API endpoint, and an IAM role. Then work through the vocabulary below and guides 1–5 before attempting timed practice.

Coming from the Solutions Architect Associate? You already know IAM, VPC, S3, and messaging. Spend your time on guides 5, 12–17, 19–20, and 24, where the ML-specific decisions live.

## Vocabulary you will use repeatedly

| Term | Working meaning | Common confusion |
|---|---|---|
| Feature | An input column the model learns from | A raw column often needs encoding or scaling before it is a useful feature |
| Label / target | The value the model is trained to predict | Unsupervised methods have no label |
| Training / validation / test set | Data to fit, to tune, and to give a final unbiased score | Tuning on the test set leaks information and inflates results |
| Overfitting | The model memorizes training data and fails on new data | High training accuracy is not success |
| Underfitting | The model is too simple to capture the pattern | More regularization makes it worse, not better |
| Hyperparameter | A setting you choose before training (learning rate, depth) | Not the same as the parameters (weights) the model learns |
| Epoch | One full pass over the training data | A step (iteration) is one batch, not one epoch |
| Inference | Using a trained model to make predictions | Real-time and batch inference have very different infrastructure |
| Endpoint | A hosted model that answers prediction requests | SageMaker AI endpoints are not the same as VPC endpoints |
| Drift | Production data or behavior moving away from the training baseline | Data drift and model quality decay are related but measured differently |
| Foundation model (FM) | A large pre-trained model adapted to many tasks | Using an FM is often a prompt or RAG problem before it is a training problem |
| Embedding | A numeric vector that captures meaning so similar items are close together | An embedding model is different from the generation model that writes answers |
| RAG | Retrieval Augmented Generation: fetch relevant documents, then give them to the FM | RAG updates knowledge without retraining; fine-tuning changes model behavior |
| Token | A chunk of text an FM reads or writes; FM pricing and limits are per token | Tokens are not words; long prompts cost money on every call |
| Agent | An FM that plans, calls tools, and keeps state across steps | An agent still needs permissions, limits, and monitoring like any app |
| Bias (fairness) | Systematic unfair difference in data or predictions across groups | Not the same as the bias term in a model or the bias in bias-variance |

## First session: 45–60 minutes

1. Read the [exam map](EXAM-MAP.md) and choose one domain to improve.
2. Read one linked guide. Write a requirement → choice → reason chain.
3. Close the page and draw the data or request path from memory.
4. Complete a scenario. Before revealing the answer, write why the nearest alternative fails.
5. Record one weak area in the [tracker](CHECKLIST.md#weak-area-log), then revisit it after a delay.

Example: "Requests arrive a few times an hour, payloads are small, and the team wants to pay nothing when idle → SageMaker Serverless Inference → it scales with traffic and bills per use." Then ask: what changes if the model needs a GPU? (Serverless Inference does not support GPUs, so you would look at a real-time endpoint or asynchronous inference instead.)

## How to judge your progress

Use three levels: **recognize** the service, **explain** its constraints, then **apply** it when a requirement changes. Mark a topic complete only at the third level. A small, familiar question set is not a pass predictor.

For real AWS practice, use a separate learning account, set a budget alarm, and delete endpoints when you finish. A forgotten real-time endpoint bills every hour it exists. The [workshops](labs/README.md) here need no account and create no cloud resources.
