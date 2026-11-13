# MLA Progress Tracker

Fork the repository or copy this file into an issue. Check a topic only when you can explain it without notes and solve a scenario about it.

## Domain 1: Data preparation

- [ ] Formats: CSV, JSON, Parquet, ORC, Avro, RecordIO-protobuf, and when each wins
- [ ] Storage for training: S3 input modes (File, FastFile, Pipe), EFS, FSx for Lustre
- [ ] Ingestion: Kinesis Data Streams, Data Firehose, Managed Service for Apache Flink, MSK, Glue, EMR
- [ ] Transformation tools: Glue, Glue DataBrew, SageMaker Data Wrangler, Spark on EMR, Athena, Lambda
- [ ] Feature engineering: scaling, normalization, binning, log transforms, encoding, imputation, outliers
- [ ] SageMaker Feature Store: online vs offline store, feature groups, point-in-time queries
- [ ] Data quality and labeling: Glue Data Quality, DataBrew profiling, SageMaker Ground Truth
- [ ] Bias: Clarify pre-training metrics, class imbalance, resampling, SMOTE, augmentation
- [ ] Sensitive data: Macie, Comprehend PII detection, masking, tokenization, KMS
- [ ] Embeddings, chunking, and vector stores: OpenSearch, RDS/Aurora pgvector, S3 Vectors

## Domain 2: Model and FM development

- [ ] Choosing an approach: AI service vs Bedrock vs JumpStart vs built-in algorithm vs custom
- [ ] AI services: Rekognition, Textract, Comprehend, Transcribe, Translate, Polly, Lex, Personalize
- [ ] Built-in algorithms: which problem each solves and its input format
- [ ] Training jobs: script mode, BYOC, distributed training, managed Spot, checkpoints, warm pools
- [ ] Hyperparameters and AMT: strategies, early stopping, regularization, learning rate, batch size
- [ ] Metrics: confusion matrix, precision, recall, F1, ROC AUC, PR AUC, RMSE, MAE, R²
- [ ] Bedrock: model selection, prompt engineering, fine-tuning, continued pre-training, distillation, Custom Model Import
- [ ] GenAI evaluation: BLEU, ROUGE, BERTScore, LLM-as-a-judge, human evaluation, RAG evaluation
- [ ] Experiments and explainability: MLflow on SageMaker AI, Clarify SHAP, Debugger, Model Registry

## Domain 3: Deployment and orchestration

- [ ] Inference options: real-time, serverless, asynchronous, batch transform
- [ ] Hosting patterns: multi-model, multi-container, inference components, inference pipelines
- [ ] Deployment guardrails: blue/green, canary, linear, shadow testing, auto-rollback
- [ ] Endpoint auto scaling: target tracking metrics, scale to zero, provisioned concurrency
- [ ] Containers and IaC: ECR, BYOC, CloudFormation, CDK, SageMaker Python SDK, Boto3
- [ ] VPC for SageMaker AI: subnets, security groups, VPC endpoints, network isolation
- [ ] MLOps: SageMaker Pipelines, Model Registry approval, CodePipeline/CodeBuild/CodeDeploy, EventBridge, Step Functions, MWAA
- [ ] RAG and agents: Bedrock Knowledge Bases, Bedrock Agents, AgentCore, Prompt Management, retraining and refresh cycles

## Domain 4: Operate, monitor, secure

- [ ] Model Monitor: data quality, model quality, bias drift, feature attribution drift
- [ ] GenAI monitoring: CloudWatch generative AI observability, Bedrock evaluations, invocation logging
- [ ] Cost: instance families (incl. Inferentia/Trainium), Spot, SageMaker Savings Plans, Inference Recommender, tagging, token cost
- [ ] Troubleshooting: CloudWatch metrics and logs, X-Ray, CloudTrail, AgentCore Observability
- [ ] Security: execution roles, Role Manager, least privilege, KMS, inter-container encryption, private networking
- [ ] Pipeline security: CodeGuru, Amazon Inspector, Config, CloudTrail
- [ ] Responsible AI: Bedrock Guardrails, Clarify, human review, credential choice for FMs

## Readiness gates

- [ ] I can eliminate answers that violate one explicit requirement.
- [ ] I can pick the inference option from traffic pattern, payload size, and latency alone.
- [ ] I can match a metric to the cost of false positives vs false negatives.
- [ ] I can explain when RAG beats fine-tuning and when it does not.
- [ ] I can explain when "least operational overhead" changes my choice.
- [ ] I can draw an MLOps pipeline from raw data to monitored endpoint with an approval gate.
- [ ] I reviewed every practice-test miss by concept, not by answer letter.
- [ ] My recent timed practice is consistently above my chosen safety target.
- [ ] I verified volatile quotas and product behavior in current AWS docs.

## Weak-area log

| Date | Scenario or concept | Why I missed it | Correct decision rule | Recheck date | Fixed? |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |
