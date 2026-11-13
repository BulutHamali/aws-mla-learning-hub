# Section 07: Data Quality, Labeling & Bias

## The idea

A model is a mirror of its data. If the data has gaps, wrong labels, or tilts toward one group, the model reflects all of it faithfully. This guide covers three checks you run **before** training: is the data **valid** (quality), is it **labeled** correctly (annotation), and is it **fair and balanced** (bias)?

## Core concepts

### Data quality validation

| Tool | What it does | Signal words |
|---|---|---|
| **AWS Glue Data Quality** | Rules written in DQDL (Data Quality Definition Language), such as completeness, uniqueness, ranges; can recommend rules and run inside Glue jobs or on catalog tables | "automated data quality rules in ETL," "fail the pipeline if quality drops" |
| **Glue DataBrew profiling** | Visual data profile: missing values, distributions, correlations; data quality rulesets | "profile the dataset," "no code" |
| **Data Wrangler Data Quality and Insights report** | Quick report on duplicates, target leakage, imbalance, anomalies inside SageMaker | "data scientist," "before training" |
| **SageMaker Model Monitor (baseline)** | Computes statistics and constraints from training data; reused later to detect drift (see [guide 24](24-Model-Monitoring.md)) | "baseline" |

### Labeling and annotation

| Option | Use when |
|---|---|
| **SageMaker Ground Truth** | Build labeled datasets with human workers: a private workforce (your staff), vendor workforce, or public crowd; supports **automated data labeling** (active learning) to reduce cost on large datasets |
| **SageMaker Ground Truth Plus** | AWS manages the labeling project and workforce for you |
| **Built-in task types** | Image classification, bounding boxes, semantic segmentation, text classification, named entity recognition, video, 3D point cloud, plus custom templates |

**THE trap:** "Label a large image dataset at lower cost while keeping humans in the loop." → **Ground Truth with automated data labeling**. "Sensitive data must only be seen by employees" → **private workforce**.

For GenAI data (MLA-C02 task 1.3.6), quality also means validating **prompt/response pairs** for fine-tuning (correct format, no toxic or private content, consistent style) and screening content safety before it enters a training set.

### Class imbalance

When 99% of records are "not fraud," a model that always says "not fraud" scores 99% accuracy and catches nothing.

| Fix | How | Watch for |
|---|---|---|
| **Oversampling** the minority class | Duplicate minority records | Overfitting to duplicates |
| **Undersampling** the majority class | Drop majority records | Losing information |
| **SMOTE** | Create synthetic minority records between neighbors | Only for numeric feature spaces; apply to training data only |
| **Class weights** | Penalize mistakes on the minority class more (for example, XGBoost `scale_pos_weight`) | No data change needed |
| **Data augmentation** | Flip, rotate, crop images; paraphrase or back-translate text | Keep augmentation realistic |
| **Better metrics** | Use precision, recall, F1, PR AUC instead of accuracy (see [guide 15](15-Evaluation-Metrics.md)) | |

**THE trap:** Resample **after** splitting, and only the training set. Resampling before the split leaks copies of the same records into the test set.

### Bias detection with SageMaker Clarify

Clarify measures bias with respect to a **facet** (a sensitive attribute such as age group or gender).

**Pre-training metrics** (on the data, before any model):

| Metric | Question it answers |
|---|---|
| **Class Imbalance (CI)** | Is one facet group under-represented in the data? |
| **Difference in Proportions of Labels (DPL)** | Does one group get the positive label more often in the data? |
| KL / JS divergence, Total Variation Distance, Kolmogorov-Smirnov | How different are the label distributions between groups? |
| Conditional Demographic Disparity (CDD) | Does disparity remain after accounting for a related attribute? |

**Post-training metrics** (on model predictions) include Difference in Positive Proportions in Predicted Labels (DPPL), Disparate Impact (DI), and differences in accuracy, recall, or precision between groups. Clarify can also explain predictions with SHAP values (see [guide 18](18-Experiments-Explainability-Registry.md)).

Mitigation options: collect more data for under-represented groups, resample or reweight by facet, remove proxy features, and re-check metrics after each change.

## Question patterns

> *"Stop the ETL job automatically when null rate exceeds 5%"* → **Glue Data Quality** rules in the Glue job
> *"Analysts need a visual profile of missing values and distributions"* → **DataBrew profile job**
> *"Label 1 million images with humans, reduce cost"* → **Ground Truth + automated data labeling**
> *"Check whether loan approval labels differ by age group before training"* → **Clarify pre-training bias (DPL)**
> *"One group is only 3% of the dataset"* → **Class Imbalance (CI)** metric; collect or resample
> *"Fraud is 0.5% of transactions and the model never predicts fraud"* → **resample / SMOTE / class weights** + use recall, F1, or PR AUC

## Pocket card

| Keyword | Answer |
|---|---|
| Data quality rules in ETL | Glue Data Quality (DQDL) |
| Visual data profiling | DataBrew |
| Quick data report in SageMaker | Data Wrangler Data Quality and Insights |
| Human labeling | Ground Truth |
| Cheaper large-scale labeling | Automated data labeling |
| Managed labeling service | Ground Truth Plus |
| Sensitive data labelers | Private workforce |
| Group under-represented | Class Imbalance (CI) |
| Label rates differ by group | DPL |
| Minority class too small | Oversample / SMOTE / class weights |
| Resampling timing | After split, training set only |

## Self-check

1. Why is accuracy misleading for imbalanced data?
2. What is the difference between a pre-training and a post-training bias metric?
3. Name two ways Ground Truth reduces labeling cost.

Reviewed: 2026-11-12. Sources: [Glue Data Quality](https://docs.aws.amazon.com/glue/latest/dg/glue-data-quality.html), [Ground Truth](https://docs.aws.amazon.com/sagemaker/latest/dg/sms.html), [Clarify pre-training bias metrics](https://docs.aws.amazon.com/sagemaker/latest/dg/clarify-measure-data-bias.html).
