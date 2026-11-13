# Exam-Domain Map

[Home](README.md) · [Diagnostic](practice/diagnostic.md) · [Tracker](CHECKLIST.md)

The [official MLA-C02 exam guide](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02.html) lists the weights below. Checked 2026-11-12. The mapping and exit questions are this project's learning aids, not an AWS claim that these notes cover every possible exam topic.

## Exam facts

| Item | MLA-C02 | Source |
|---|---|---|
| Scored / unscored questions | 50 scored, 15 unscored (unscored are not identified) | [Exam guide](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02.html) |
| Beta length | 85 questions, 170 minutes, English only | [Exam page](https://aws.amazon.com/certification/certified-machine-learning-engineer-associate/) |
| Question types | Multiple choice and multiple response | Exam guide |
| Passing score | 720 on a 100–1,000 scale; compensatory (you pass overall, not per domain) | Exam guide |
| Guessing | Unanswered = wrong; no penalty for guessing | Exam guide |
| Beta results | The exam page says beta results are typically available within 5 business days; the exam guide notes the standard pass/fail designation does not apply to the beta version | Exam page, exam guide |

Always confirm the current format, price, and language availability on the official page before booking.

## Domains and where to study

| Domain | Weight | Start with | Apply it |
|---|---|---|---|
| 1. Data Preparation for ML and AI | 28% | [storage](topic-guides/02-Data-Storage-Formats.md), [ingestion](topic-guides/03-Ingestion-Streaming.md), [transformation](topic-guides/04-Transformation-Tools.md), [features](topic-guides/05-Feature-Engineering.md), [Feature Store](topic-guides/06-Feature-Store.md), [quality and bias](topic-guides/07-Data-Quality-Labeling-Bias.md), [sensitive data](topic-guides/08-Sensitive-Data.md), [embeddings and RAG data](topic-guides/09-Embeddings-RAG-Data.md) | Diagnostic 1–3; workshop 1 |
| 2. ML Model and FM Development | 24% | [modeling approach](topic-guides/10-Choosing-Modeling-Approach.md), [AI services](topic-guides/11-AWS-AI-Services.md), [algorithms](topic-guides/12-SageMaker-Built-in-Algorithms.md), [training](topic-guides/13-SageMaker-Training.md), [tuning](topic-guides/14-Hyperparameters-Tuning.md), [metrics](topic-guides/15-Evaluation-Metrics.md), [Bedrock FMs](topic-guides/16-Bedrock-Foundation-Models.md), [GenAI evaluation](topic-guides/17-GenAI-Evaluation.md), [experiments](topic-guides/18-Experiments-Explainability-Registry.md) | Diagnostic 4–6; workshop 2 |
| 3. Deployment and Orchestration | 24% | [inference options](topic-guides/19-Inference-Options.md), [deployment and scaling](topic-guides/20-Deployment-Strategies-Scaling.md), [containers, IaC, VPC](topic-guides/21-Containers-IaC-VPC.md), [MLOps and CI/CD](topic-guides/22-MLOps-CICD.md), [RAG and agents](topic-guides/23-RAG-Agents-Production.md) | Diagnostic 7–8; workshop 3 |
| 4. Operating, Monitoring, and Securing | 24% | [monitoring](topic-guides/24-Model-Monitoring.md), [cost and performance](topic-guides/25-Cost-Performance.md), [security](topic-guides/26-Security.md), [responsible AI](topic-guides/27-Responsible-AI-Guardrails.md) | Diagnostic 9–10; workshop 4 |

## Exit questions by task

Use the official task IDs to organize your weak-area log. These prompts paraphrase the skills into things you can say or draw without notes.

| Task | Explain or demonstrate without notes |
|---|---|
| 1.1 Collect and store data | Which format and storage service fit this access pattern, and how does training read it (File, FastFile, Pipe, EFS, FSx for Lustre)? Where do vectors live? |
| 1.2 Transform and engineer features | Which tool fits the user (code vs no-code) and data size? Which transform fixes this feature's problem? How should documents be chunked for RAG? |
| 1.3 Validate quality and manage bias | How do you detect bad data before training, label new data, and measure and fix class imbalance or pre-training bias? |
| 2.1 Choose a modeling approach | AI service, Bedrock FM, JumpStart, built-in algorithm, or custom code: which meets the requirement with the least effort? RAG or fine-tuning? |
| 2.2 Train, fine-tune, customize | Which hyperparameter or training setting fixes this symptom (overfitting, slow training, cost)? When do you prompt-engineer vs fine-tune? |
| 2.3 Analyze and evaluate | Which metric matches the business cost of errors? How do you evaluate generated text and RAG retrieval? How do you explain one prediction? |
| 3.1 Deployment infrastructure | Real-time, serverless, asynchronous, or batch? One model or many per endpoint? Which FM hosting option? |
| 3.2 Provision and configure | Which scaling metric, container approach, and VPC setup? How is a knowledge base or agent runtime provisioned? |
| 3.3 Orchestration and CI/CD | What triggers retraining, who approves a model version, and how does a bad release roll back? How are prompts and agents versioned? |
| 4.1 Monitor inference | What baseline does each Model Monitor type compare against? How do you watch FM quality and agent tool failures? |
| 4.2 Cost and performance | Which instance family, purchasing option, and right-sizing tool? Where do token and embedding costs come from? |
| 4.3 Secure workloads | Which role does SageMaker AI assume, how is traffic kept private, who can decrypt artifacts, and which guardrail blocks sensitive output? |

Task sources: [domain 1](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain1.html), [domain 2](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain2.html), [domain 3](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain3.html), [domain 4](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain4.html), [in-scope services](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/mla-02-in-scope-services.html).

## MLA-C01 vs MLA-C02

| | MLA-C01 | MLA-C02 |
|---|---|---|
| Status (as of 2026-11-12) | English retired 2026-09-28; Japanese, Korean, Simplified Chinese until C02 general availability | Beta from 2026-09-29; general availability date to be announced |
| Domain 1 | Data Preparation for ML, 28% | Data Preparation for ML and AI, 28% |
| Domain 2 | ML Model Development, 26% | ML Model and Foundation Model Development, 24% |
| Domain 3 | Deployment and Orchestration of ML Workflows, 22% | Deployment and Orchestration of ML and AI Workflows, 24% |
| Domain 4 | ML Solution Monitoring, Maintenance, and Security, 24% | Operating, Monitoring, and Securing ML and AI Solutions, 24% |
| New emphasis | (baseline) | Bedrock FMs, RAG, vector stores, embeddings, agents and AgentCore, prompt management, GenAI evaluation (BLEU, ROUGE, BERTScore, LLM-as-a-judge), Bedrock Guardrails, token cost |
| Dropped from service list | | Kendra, Fraud Detector, Lookout family, Mechanical Turk, A2I, Q (as named services) |

If you are taking MLA-C01 in a non-English language, everything here still applies; you can skim guides 9, 16, 17, 23, and the GenAI parts of 24–27.

## Coverage limits

The topic index is a reading list, not proof of mastery. The diagnostic samples only a few decisions per domain. Service quotas, regional availability, and the official in-scope list need independent verification. See [the audit record](AUDIT.md) for what was checked and what was not.
