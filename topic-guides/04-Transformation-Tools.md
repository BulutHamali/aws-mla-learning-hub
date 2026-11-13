# Section 04: Transformation Tools

## The idea

All of these tools wash and chop vegetables. The difference is the kitchen. **Glue DataBrew** is a food processor with buttons: no recipe-writing, point and click. **SageMaker Data Wrangler** is the same idea but sitting inside the ML kitchen, with a direct line to training. **AWS Glue** is a commercial kitchen run by code (Spark), serverless. **Amazon EMR** is renting the whole restaurant: maximum control, maximum responsibility. **Athena** is asking a question in SQL and getting an answer without cooking at all. **Lambda** is a single chef handling one plate at a time as orders come in.

The exam picks between them using three signals: **who is doing the work (code or no-code), how big is the data, and where does the output go next.**

## Core concepts

| Tool | Interface | Sweet spot | Signal words |
|---|---|---|---|
| **AWS Glue DataBrew** | Visual, no code, 250+ built-in transforms | Analysts cleaning and profiling data; recipe reuse | "no code," "business analysts," "visual," "profile data" |
| **SageMaker Data Wrangler** (in SageMaker Canvas / Studio) | Visual, ML-focused, can add custom code | Data prep feeding ML: quick model insights, bias report, export to Pipelines or Feature Store | "data scientists," "prepare features for training," "export to SageMaker Pipelines" |
| **AWS Glue (ETL jobs)** | Spark (PySpark/Scala) or visual Glue Studio; serverless | Scheduled, large-scale ETL across sources; Data Catalog | "serverless ETL," "join sources," "Spark without managing clusters" |
| **Amazon EMR** | Spark, Hive, Presto, custom; EC2, EKS, or Serverless | Very large or custom big-data processing with tuning control | "existing Spark/Hadoop code," "fine-grained cluster control" |
| **Amazon Athena** | SQL over S3 (serverless) | Ad hoc exploration, quick feature queries, CTAS to write Parquet | "SQL," "ad hoc," "query data in S3" |
| **SageMaker Processing jobs** | Your script in a managed container (scikit-learn, Spark, custom) | Pre/post-processing and evaluation steps inside an ML pipeline | "run preprocessing as part of the pipeline," "evaluate model" |
| **AWS Lambda** | Function per event | Lightweight per-record transforms on streams or S3 events | "transform each record," "on arrival" |

**THE trap:** "Business analysts with no coding skills must clean and normalize data." → **Glue DataBrew** (or Data Wrangler if the scenario is clearly about ML in SageMaker). Not Glue ETL jobs or EMR, which need code.

**THE trap:** "Data scientists want to prepare data and then automatically run the same steps in production." → **Data Wrangler** flow exported to a **SageMaker Pipeline** (or a Processing job). Reproducibility is the key word.

### Streaming transformation

- **Lambda** for simple per-record cleanup (Firehose can invoke Lambda inline).
- **Managed Service for Apache Flink** or **Spark Structured Streaming on EMR/Glue** for stateful, windowed work.

### Data Catalog and governance

- The **Glue Data Catalog** is the shared metadata store for Athena, Glue, EMR, and Redshift Spectrum.
- **Glue crawlers** infer schemas and partitions.
- **Lake Formation** adds fine-grained permissions (table, column, row) on top of the catalog.

## Question patterns

> *"Visual tool to profile data quality and apply transforms, no code"* → **Glue DataBrew**
> *"Data scientist in SageMaker Studio wants to explore, transform, check bias, and export to a training pipeline"* → **SageMaker Data Wrangler**
> *"Nightly serverless Spark job joins five sources into a training table"* → **AWS Glue** job, scheduled by a trigger or workflow
> *"Lift-and-shift of existing complex Spark jobs with custom libraries"* → **Amazon EMR**
> *"Quick SQL check of label distribution in S3 data"* → **Athena**
> *"Run a scikit-learn preprocessing script as a step before training"* → **SageMaker Processing job**
> *"Normalize each record as it arrives in Firehose"* → **Lambda transform** on the delivery stream

## Pocket card

| Keyword | Answer |
|---|---|
| No code, analysts, recipes | Glue DataBrew |
| ML-focused visual prep, export to pipeline | SageMaker Data Wrangler |
| Serverless Spark ETL | AWS Glue |
| Existing Spark/Hadoop, cluster control | Amazon EMR |
| SQL on S3 | Athena |
| Script step inside ML pipeline | SageMaker Processing |
| Per-record transform on events | Lambda |
| Schema discovery | Glue crawler + Data Catalog |
| Column/row-level data lake permissions | Lake Formation |

## Self-check

1. Give one reason to choose Data Wrangler over DataBrew, and one for the reverse.
2. When is Athena enough, and when do you need Glue?
3. What does a Processing job give you that a notebook does not?

Reviewed: 2026-11-12. Sources: [Glue DataBrew](https://docs.aws.amazon.com/databrew/latest/dg/what-is.html), [Data Wrangler](https://docs.aws.amazon.com/sagemaker/latest/dg/canvas-data-prep.html), [SageMaker Processing](https://docs.aws.amazon.com/sagemaker/latest/dg/processing-job.html).
