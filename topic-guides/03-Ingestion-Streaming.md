# Section 03: Ingestion & Streaming

## The idea

Batch ingestion is the weekly grocery run: you collect everything at once and process it later. Streaming is a conveyor belt at a factory: items arrive continuously and you act on each one as it passes. Most ML systems need both: batch for training data, streaming for fresh features and real-time predictions.

On AWS, the conveyor belts have different personalities. **Kinesis Data Streams** is a belt you manage (you decide its width and who reads from it, and you can replay). **Amazon Data Firehose** is a delivery truck: it picks up the stream and drops it into S3, Redshift, or OpenSearch with no code. **Managed Service for Apache Flink** is a worker standing at the belt doing real-time math on items as they go by.

## Core concepts

### The streaming services

| Service | What it is | Use when | Watch for |
|---|---|---|---|
| **Kinesis Data Streams** | Durable, ordered stream with retention and replay | Multiple consumers, custom processing, replay needed | Capacity mode: on-demand or provisioned shards; ordering is per partition key |
| **Amazon Data Firehose** | Fully managed delivery to S3, Redshift, OpenSearch, Splunk, HTTP endpoints | "Load streaming data into S3 with least effort"; can convert JSON to Parquet/ORC and invoke Lambda for transforms | Buffers by size/time, so near real time rather than instant; no replay |
| **Managed Service for Apache Flink** | Managed Apache Flink for stateful stream processing | Real-time aggregations, windowed features, anomaly scores on the stream | You write Flink (Java, Python, SQL) |
| **Amazon MSK** | Managed Apache Kafka | Existing Kafka producers/consumers, Kafka ecosystem | More to operate than Kinesis unless you use MSK Serverless |
| **Kinesis Video Streams** | Ingests video and media streams | Camera feeds for computer vision | Separate from Data Streams |
| **AWS Lambda** | Event-driven functions | Light per-record transforms on streams (see [guide 04](04-Transformation-Tools.md)) | 15-minute limit; not for heavy joins |

**THE trap:** "Deliver clickstream data to S3 in Parquet format with the least operational overhead." → **Data Firehose** with record format conversion. Kinesis Data Streams alone does not write to S3; it needs a consumer.

**THE trap:** "Two applications must read the same stream independently and reprocess yesterday's data." → **Kinesis Data Streams** (retention and replay). Firehose has no replay; SQS deletes messages after processing.

### Batch ingestion and merging sources

| Need | Strong first candidate |
|---|---|
| Crawl S3 data and register schemas | AWS Glue crawler → Glue Data Catalog |
| Serverless Spark ETL to join RDS, DynamoDB, and S3 data | AWS Glue jobs |
| Large-scale Spark, Hive, or custom frameworks with more control | Amazon EMR (on EC2, EKS, or Serverless) |
| SQL over files in S3 | Amazon Athena |
| Pull from a relational source on a schedule | Glue JDBC connection or AWS DMS |
| Copy files from on premises or another cloud | AWS DataSync |
| Govern access to the data lake by table/column | AWS Lake Formation |

### Troubleshooting ingestion capacity

- **Kinesis `ProvisionedThroughputExceededException`**: too much traffic for the provisioned shards, or a **hot partition key** sending most records to one shard. Fix: better partition key distribution, add shards, or switch to on-demand mode. Consumers can use **enhanced fan-out** so each gets dedicated read throughput.
- **Firehose delivery lag**: buffering hints (size/interval) control how often files land in S3. Smaller buffers = fresher data but more, smaller files.
- **Glue job running out of memory**: more or larger workers (DPUs), or partition the input.

## Question patterns

> *"Stream IoT readings into S3 for later training, minimal code"* → **Data Firehose → S3**
> *"Compute a rolling 5-minute average per device and feed it to a real-time model"* → **Managed Service for Apache Flink** (stateful windows)
> *"Existing on-prem Kafka producers must keep working after migration"* → **Amazon MSK**
> *"Ordered events, multiple independent consumers, replay"* → **Kinesis Data Streams**
> *"Throttling errors on one shard while others are idle"* → **hot partition key**; improve the key
> *"Join customer records in RDS with clickstream in S3 into one training table, serverless"* → **AWS Glue** job
> *"Video from warehouse cameras for object detection"* → **Kinesis Video Streams** + Rekognition or a SageMaker AI model

## Pocket card

| Keyword | Answer |
|---|---|
| Stream to S3/Redshift/OpenSearch, no code | Data Firehose |
| JSON → Parquet on the way into S3 | Firehose record format conversion |
| Replay, multiple consumers, ordering | Kinesis Data Streams |
| Real-time windowed aggregation | Managed Service for Apache Flink |
| Kafka compatibility | Amazon MSK |
| Video ingestion | Kinesis Video Streams |
| Serverless Spark ETL, join sources | AWS Glue |
| Big Spark/Hadoop with control | Amazon EMR |
| One hot shard throttled | Fix partition key |
| Many consumers competing for reads | Enhanced fan-out |

## Self-check

1. Why can't Firehose replace Kinesis Data Streams when two consumers need replay?
2. What causes a hot shard, and how do you fix it?
3. When would you choose EMR over Glue?

Reviewed: 2026-11-12. Sources: [Kinesis Data Streams concepts](https://docs.aws.amazon.com/streams/latest/dev/key-concepts.html), [Firehose record format conversion](https://docs.aws.amazon.com/firehose/latest/dev/record-format-conversion.html), [Managed Service for Apache Flink](https://docs.aws.amazon.com/managed-flink/latest/java/what-is.html).
