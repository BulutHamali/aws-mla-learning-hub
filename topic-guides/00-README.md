# MLA Topic Guides: Study Index

28 topic guides for the AWS Certified Machine Learning Engineer – Associate exam. Every guide follows the same pattern:

1. **The idea**: the service or concept explained from zero with an everyday analogy
2. **Core concepts**: the facts, tables, and explicit "THE trap" callouts
3. **Question patterns**: realistic scenarios with the answer and the signal words that point to it
4. **Pocket card**: a keyword → answer table for rapid review
5. **Self-check and sources**: questions to answer without notes, plus the AWS pages behind the claims

Use the [exam-domain map](../EXAM-MAP.md) for the official weights and the [audit record](../AUDIT.md) for what was checked. The groups below follow the exam domains; they are a suggested reading sequence, not an AWS ranking of question frequency.

## Suggested reading order

### 0. Foundations
| # | Guide | Owns the questions about |
|---|---|---|
| 01 | [ML Foundations](01-ML-Foundations.md) | problem types, bias-variance, the ML lifecycle, where AWS services fit |

### 1. Data preparation for ML and AI
| # | Guide | Owns the questions about |
|---|---|---|
| 02 | [Data Storage & Formats](02-Data-Storage-Formats.md) | Parquet vs CSV vs RecordIO, S3 input modes, EFS, FSx for Lustre |
| 03 | [Ingestion & Streaming](03-Ingestion-Streaming.md) | Kinesis, Firehose, Flink, MSK, merging sources |
| 04 | [Transformation Tools](04-Transformation-Tools.md) | Glue, DataBrew, Data Wrangler, EMR, Athena, Lambda |
| 05 | [Feature Engineering](05-Feature-Engineering.md) | scaling, encoding, binning, imputation, outliers |
| 06 | [Feature Store](06-Feature-Store.md) | online vs offline, training/serving skew, point-in-time joins |
| 07 | [Data Quality, Labeling & Bias](07-Data-Quality-Labeling-Bias.md) | Glue Data Quality, Ground Truth, Clarify, class imbalance |
| 08 | [Sensitive Data](08-Sensitive-Data.md) | PII discovery, masking, redaction, encryption |
| 09 | [Embeddings & RAG Data](09-Embeddings-RAG-Data.md) | embeddings, chunking, vector stores, FM fine-tuning data |

### 2. Model and foundation model development
| # | Guide | Owns the questions about |
|---|---|---|
| 10 | [Choosing a Modeling Approach](10-Choosing-Modeling-Approach.md) | build vs buy, RAG vs fine-tuning, cost/latency trade-offs |
| 11 | [AWS AI Services](11-AWS-AI-Services.md) | Rekognition, Textract, Comprehend, Transcribe, and friends |
| 12 | [SageMaker Built-in Algorithms](12-SageMaker-Built-in-Algorithms.md) | which algorithm for which problem |
| 13 | [SageMaker Training](13-SageMaker-Training.md) | script mode, BYOC, distributed training, Spot, checkpoints |
| 14 | [Hyperparameters & Tuning](14-Hyperparameters-Tuning.md) | AMT, early stopping, regularization, overfitting fixes |
| 15 | [Evaluation Metrics](15-Evaluation-Metrics.md) | precision/recall, ROC, regression metrics, thresholds |
| 16 | [Bedrock & Foundation Models](16-Bedrock-Foundation-Models.md) | model choice, prompting, fine-tuning, import, throughput |
| 17 | [GenAI Evaluation](17-GenAI-Evaluation.md) | BLEU, ROUGE, BERTScore, LLM-as-a-judge, RAG evaluation |
| 18 | [Experiments, Explainability & Registry](18-Experiments-Explainability-Registry.md) | MLflow, Clarify SHAP, Debugger, Model Registry |

### 3. Deployment and orchestration
| # | Guide | Owns the questions about |
|---|---|---|
| 19 | [Inference Options](19-Inference-Options.md) | real-time vs serverless vs async vs batch, multi-model hosting |
| 20 | [Deployment Strategies & Scaling](20-Deployment-Strategies-Scaling.md) | blue/green, canary, shadow, auto scaling metrics |
| 21 | [Containers, IaC & VPC](21-Containers-IaC-VPC.md) | ECR, BYOC, CDK/CloudFormation, private endpoints |
| 22 | [MLOps & CI/CD](22-MLOps-CICD.md) | SageMaker Pipelines, CodePipeline, retraining triggers |
| 23 | [RAG & Agents in Production](23-RAG-Agents-Production.md) | Knowledge Bases, Agents, AgentCore, Prompt Management |

### 4. Operating, monitoring, and securing
| # | Guide | Owns the questions about |
|---|---|---|
| 24 | [Model Monitoring](24-Model-Monitoring.md) | Model Monitor, drift, A/B tests, GenAI observability |
| 25 | [Cost & Performance](25-Cost-Performance.md) | instance families, Spot, Savings Plans, token cost |
| 26 | [Security](26-Security.md) | roles, network isolation, KMS, auditing, pipeline scanning |
| 27 | [Responsible AI & Guardrails](27-Responsible-AI-Guardrails.md) | Bedrock Guardrails, fairness, human review |

### Final review (read last, and on exam morning)
| # | Guide | |
|---|---|---|
| 28 | [Exam Traps & Key Patterns](28-Exam-Traps-KeyPatterns.md) | the greatest-hits trap list and exam technique |

## How to use these guides
1. **First pass:** read in the order above. The analogies do the heavy lifting.
2. **Second pass:** cover the pocket cards' right columns and quiz yourself from the keywords.
3. **After practice tests:** for every miss, come back to that topic's "Question patterns" section and find the signal words you skipped.
4. **Exam morning:** skim guide 28 and each guide's pocket card only. Nothing new on exam day.
