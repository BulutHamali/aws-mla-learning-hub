# Short Diagnostic

[Home](../README.md) · [Exam map](../EXAM-MAP.md) · [Weak-area log](../CHECKLIST.md#weak-area-log)

Allow 20–25 minutes. Write your choice, reasoning, and confidence before opening each answer. For questions marked "choose TWO," select two responses. All scenarios are original. This small diagnostic locates misconceptions; its score does not predict an exam result.

## 1. Training starts slowly

A team trains a PyTorch model on 4 TB of images in S3. Each job spends a long time before the first epoch begins, and the instance disk nearly fills up. The training code reads ordinary files. What is the best first change?

A. Attach a larger EBS volume and keep File mode.
B. Switch the input channel to FastFile mode.
C. Convert all images to CSV.
D. Move the images to DynamoDB.

<details>
<summary>Answer, alternatives, and next step</summary>

**B.** FastFile mode streams S3 objects on demand behind a file interface, so training starts without copying 4 TB first and the code doesn't change. A treats the symptom and keeps the long copy; C makes no sense for images; D is not a training data store. If the same data is read for many epochs across many instances and throughput becomes the bottleneck, evaluate FSx for Lustre.

Task 1.1. Review [storage and formats](../topic-guides/02-Data-Storage-Formats.md). What changes if the code expects a stream of RecordIO records?

</details>

## 2. Rare fraud

Fraud is 0.3% of transactions. A classifier reports 99.7% accuracy but catches almost no fraud. Which TWO actions address the problem? (choose TWO)

A. Report accuracy to stakeholders as proof of success.
B. Apply class weighting or resample the training set (after splitting).
C. Evaluate with recall, F1, or PR AUC instead of accuracy.
D. Oversample the full dataset before splitting into train and test.
E. Remove the minority class from training.

<details>
<summary>Answers, alternatives, and next step</summary>

**B and C.** The model learned to always predict "not fraud." Weighting or resampling makes minority errors matter, and the right metric reveals whether fraud is caught. A hides the failure; D leaks duplicated records into the test set; E removes what you want to detect.

Task 1.3. Review [data quality and bias](../topic-guides/07-Data-Quality-Labeling-Bias.md) and [metrics](../topic-guides/15-Evaluation-Metrics.md). If retraining is impossible this week, what single setting could raise recall?

</details>

## 3. Chatbot over changing documents

A support assistant must answer from 20,000 internal articles that change daily and must cite sources. The team wants minimal custom code. Which approach fits best?

A. Fine-tune an FM on the articles every night.
B. Amazon Bedrock Knowledge Bases with RetrieveAndGenerate and a scheduled sync.
C. Raise the model temperature so it covers more topics.
D. Train a BlazingText classifier on article titles.

<details>
<summary>Answer, alternatives, and next step</summary>

**B.** RAG keeps knowledge current by re-indexing, and RetrieveAndGenerate returns citations. A is expensive, slow to refresh, and doesn't give citations; C increases randomness, not knowledge; D classifies text but doesn't answer questions.

Tasks 1.2 and 3.2. Review [embeddings and RAG data](../topic-guides/09-Embeddings-RAG-Data.md) and [RAG in production](../topic-guides/23-RAG-Agents-Production.md). Answers now miss exact product codes. What retrieval setting helps?

</details>

## 4. Least effort for documents

A bank wants to pull key-value pairs and tables from scanned loan applications. No ML team exists. What is the best fit?

A. Train an Object Detection model on SageMaker AI.
B. Amazon Comprehend custom entity recognition on the image files.
C. Amazon Textract with forms and tables analysis.
D. Amazon Rekognition label detection.

<details>
<summary>Answer, alternatives, and next step</summary>

**C.** Textract extracts text, forms, and tables from documents with an API call. A is heavy custom work; B analyzes text, not images; D finds objects and scene text, not document structure.

Task 2.1. Review [AI services](../topic-guides/11-AWS-AI-Services.md). What would you add to classify the sentiment of a free-text comment field?

</details>

## 5. Diverging loss

During training, loss decreases for a few steps, then jumps and becomes NaN. Which change should be tried first?

A. Increase the learning rate.
B. Decrease the learning rate and check inputs for invalid values.
C. Add more epochs.
D. Remove early stopping.

<details>
<summary>Answer, alternatives, and next step</summary>

**B.** A too-large learning rate (or exploding gradients, or bad input values) causes divergence. A makes it worse; C and D don't address instability. Gradient clipping and input normalization are also reasonable next steps.

Task 2.2. Review [hyperparameters and tuning](../topic-guides/14-Hyperparameters-Tuning.md). How would SageMaker Debugger detect this automatically?

</details>

## 6. Comparing summarization models

A team must choose between three Bedrock FMs for summarizing support tickets. They have 500 tickets with reference summaries and want an automated, repeatable comparison. What fits best?

A. Ask one engineer to read a few outputs.
B. A Bedrock model evaluation job on the 500 tickets using ROUGE-style and LLM-as-a-judge metrics.
C. Compare models by price per token only.
D. Use BLEU because it was designed for summarization.

<details>
<summary>Answer, alternatives, and next step</summary>

**B.** It compares models on the team's own data with repeatable metrics. A is not repeatable or scalable; C ignores quality; D confuses BLEU (translation) with ROUGE (summarization). Human evaluation can be added for tone.

Tasks 2.1 and 2.3. Review [GenAI evaluation](../topic-guides/17-GenAI-Evaluation.md). What extra metric matters if summaries must not add facts?

</details>

## 7. Big payloads, long processing

Radiology images of 400 MB each arrive a few times an hour. Inference takes 12 minutes per image on a GPU. Clients should be notified when results are ready, and cost should be minimal when idle. Which option fits?

A. Serverless Inference.
B. Real-time endpoint with a 60-second timeout.
C. Asynchronous inference with SNS notifications and scale to zero.
D. AWS Lambda with the model in a layer.

<details>
<summary>Answer, alternatives, and next step</summary>

**C.** Asynchronous inference supports payloads up to 1 GB and processing up to 1 hour, can notify through SNS, and can scale to zero instances. A has no GPU and smaller limits; B can't run 12 minutes per request; D lacks GPUs and has a 15-minute limit and size constraints.

Task 3.1. Review [inference options](../topic-guides/19-Inference-Options.md). What changes if the whole archive of a million images must be scored once?

</details>

## 8. Retrain on drift

A Model Monitor data quality schedule runs hourly on a production endpoint. The team wants retraining to start automatically when violations appear, with minimal custom code. Which design fits?

A. A Lambda function that polls the violations folder every minute.
B. A CloudWatch alarm on the Model Monitor metric, an EventBridge rule, and a SageMaker Pipelines execution.
C. Email the data scientist to retrain manually.
D. Delete and recreate the endpoint daily.

<details>
<summary>Answer, alternatives, and next step</summary>

**B.** Model Monitor publishes metrics to CloudWatch; alarms and EventBridge connect them to a pipeline run. A is polling code to maintain; C is manual; D doesn't retrain anything.

Task 3.3. Review [MLOps and CI/CD](../topic-guides/22-MLOps-CICD.md). Where would you add a human approval before the new model goes live?

</details>

## 9. Accuracy in production

A churn model's input distributions look stable, but the business suspects accuracy is falling. Actual churn labels become available 30 days after each prediction. What should the team set up?

A. A data quality monitor only.
B. A model quality monitor that merges captured predictions with ground truth labels as they arrive.
C. Increase the endpoint instance size.
D. Bedrock Guardrails.

<details>
<summary>Answer, alternatives, and next step</summary>

**B.** Model quality monitoring compares predictions with actual outcomes, which needs ground truth. A detects input drift, which isn't happening here (concept drift can lower accuracy with stable inputs). C affects latency, not accuracy; D is for GenAI safety.

Task 4.1. Review [model monitoring](../topic-guides/24-Model-Monitoring.md). Which kind of drift changes accuracy while inputs look stable?

</details>

## 10. Access denied

A training job fails with AccessDenied when reading an S3 object encrypted with a customer managed KMS key. The data scientist who started the job can open the object in the console. Which TWO should be checked? (choose TWO)

A. The SageMaker AI execution role's S3 permissions.
B. The data scientist's console password.
C. The KMS key policy allows the execution role to decrypt.
D. The endpoint's auto scaling policy.
E. The Bedrock Guardrail version.

<details>
<summary>Answers, alternatives, and next step</summary>

**A and C.** The job runs as its execution role, not as the person who launched it, and SSE-KMS objects also require KMS permissions. B, D, and E are unrelated to the job's data access.

Task 4.3. Review [security](../topic-guides/26-Security.md). How would you force every future training job to use a VPC and network isolation?

</details>

## Use your results

Treat each item as one diagnostic decision. For "choose TWO" questions, record a miss unless you chose exactly both correct options. Log a guessed answer or a high-confidence miss even if your total looks good. Revisit the linked concept, explain one changed requirement, and retry after 48 hours without reading the answer first.
