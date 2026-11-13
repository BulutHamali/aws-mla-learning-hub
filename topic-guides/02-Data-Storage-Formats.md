# Section 02: Data Storage & Formats

## The idea

Picture a library. **S3** is the giant warehouse in the basement: it holds everything cheaply, forever, but you have to walk down and fetch boxes. **EFS** is a shared reading room many people can sit in at once. **FSx for Lustre** is a high-speed conveyor belt that streams pages to hundreds of readers at the same moment. The **file format** is how each book is bound: a CSV is a loose stack of pages you must read front to back; Parquet is a book with an index so you can jump straight to the chapter (column) you need.

For ML, the question is always: **how fast does the training job need to read the data, how big is it, and how will it be queried?**

## Core concepts

### File formats

| Format | Layout | Best for | Watch for |
|---|---|---|---|
| **CSV** | Row-based text | Simple, human-readable, many built-in algorithms accept it | No schema, large, slow to scan |
| **JSON / JSON Lines** | Row-based, nested | Semi-structured events, API payloads, FM fine-tuning datasets (JSONL) | Verbose; nested fields need flattening |
| **Parquet** | **Columnar**, compressed | Analytics with Athena/Glue/Spark, reading a few columns of wide tables | Not human-readable |
| **ORC** | Columnar, compressed | Hive/Spark ecosystems | Similar role to Parquet |
| **Avro** | Row-based binary with schema | Streaming and schema evolution (Kafka) | Less efficient for column scans |
| **RecordIO-protobuf** | Binary records | Many SageMaker AI built-in algorithms; efficient with **Pipe mode** | Needs conversion |
| **Images, audio, text files** | Unstructured objects in S3 | Computer vision, speech, documents for RAG | Usually paired with a manifest or metadata file |

**THE trap:** "Queries scan a few columns of a huge dataset and cost too much in Athena." → convert CSV to **Parquet (or ORC)** and **partition** by a common filter such as date. Columnar formats read only the columns you ask for.

### How SageMaker AI training reads data

| Option | How it works | Use when |
|---|---|---|
| **File mode** (default) | Copies the full dataset from S3 to the instance's disk before training starts | Small to medium data; simplest |
| **FastFile mode** | Exposes S3 objects as files and streams them on demand, so training starts without a full copy | Large datasets, sequential reads, no code changes for file-based readers |
| **Pipe mode** | Streams data from S3 directly into the algorithm through a Unix pipe | Built-in algorithms and code written for streaming (RecordIO); historically the answer for "start faster, less disk" |
| **Amazon EFS** | Mounts a shared file system | Data already lives in EFS; many jobs share it |
| **Amazon FSx for Lustre** | High-throughput parallel file system, can link to an S3 bucket | Very large datasets, many epochs, distributed training that needs maximum read throughput |

**THE trap:** "Training job spends a long time downloading data before it starts." → **FastFile or Pipe mode**, or **FSx for Lustre** if the same data is read many times by many instances. Bigger EBS volumes do not fix download time.

### Storage choices by requirement

| Requirement | Strong first candidate |
|---|---|
| Durable, cheap data lake for raw and processed data | Amazon S3 (with lifecycle rules to S3 Glacier for old data) |
| Shared POSIX file system across notebooks and jobs | Amazon EFS |
| Highest throughput for distributed training | FSx for Lustre linked to S3 |
| Operational data you extract from | RDS, DynamoDB, DocumentDB, Redshift |
| Search and vector similarity | OpenSearch Service (see [guide 09](09-Embeddings-RAG-Data.md)) |
| Move on-premises data into AWS | DataSync (one-time or scheduled transfer), Storage Gateway (ongoing hybrid access) |

### Troubleshooting capacity

- **S3 request throttling (503 Slow Down)**: spread objects across more prefixes; S3 scales per prefix.
- **Too many tiny files**: training and Athena slow down. Compact them into larger files (roughly 100 MB to 1 GB is a common target).
- **Disk full on training instance in File mode**: increase the volume, or switch to FastFile/Pipe.
- **Kinesis throttling**: see [guide 03](03-Ingestion-Streaming.md).

## Question patterns

> *"Reduce Athena cost for queries that filter by date and read 3 of 200 columns"* → **Parquet + partition by date**
> *"Built-in algorithm, 2 TB dataset, training should start immediately"* → **Pipe mode** (RecordIO) or **FastFile mode**
> *"Distributed training over 50 epochs on the same 10 TB image set; data loading is the bottleneck"* → **FSx for Lustre** linked to the S3 bucket
> *"Several data scientists' notebooks and training jobs need the same shared files"* → **EFS**
> *"Store schema-evolving events from Kafka"* → **Avro**
> *"Prepare a dataset for Bedrock fine-tuning"* → **JSONL** prompt/completion records in S3 (see [guide 16](16-Bedrock-Foundation-Models.md))

## Pocket card

| Keyword | Answer |
|---|---|
| Read few columns, analytics | Parquet / ORC |
| Schema evolution in streams | Avro |
| Built-in algorithm, streaming input | RecordIO-protobuf + Pipe mode |
| Slow start from S3 download | FastFile / Pipe mode |
| Max throughput, many epochs, many instances | FSx for Lustre |
| Shared file system | EFS |
| Cheap long-term archive | S3 Glacier storage classes |
| On-prem to S3 transfer | DataSync |
| Many tiny files | Compact into larger files |

## Self-check

1. Why does Parquet make Athena cheaper?
2. When would you pick FSx for Lustre over FastFile mode?
3. A training job's disk fills up in File mode. Give two fixes.

Reviewed: 2026-11-12. Sources: [Training input modes](https://docs.aws.amazon.com/sagemaker/latest/dg/model-access-training-data.html), [Common data formats for training](https://docs.aws.amazon.com/sagemaker/latest/dg/cdf-training.html), [Athena performance tuning](https://docs.aws.amazon.com/athena/latest/ug/performance-tuning.html).
