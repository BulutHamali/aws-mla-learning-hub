# Section 06: SageMaker Feature Store

## The idea

Imagine a restaurant where the prep cooks chop onions one way for the cooking class (training) and a different way for dinner service (production). The dish tastes different every night and nobody knows why. A **feature store** is a single, labeled pantry: features are prepared once, stored with timestamps, and both training and serving take from the same shelf.

That mismatch has a name: **training/serving skew**. Feature Store exists to prevent it, and to let teams reuse features instead of rebuilding them.

## Core concepts

### Building blocks

| Concept | Meaning |
|---|---|
| **Feature group** | A table of features with a schema, like a table in a database |
| **Record identifier** | The key (customer_id, device_id) |
| **Event time** | Timestamp of when the feature value was true; required on every record |
| **Online store** | Low-latency (milliseconds) store holding the **latest** value per record, for real-time inference |
| **Offline store** | Historical, append-only data in S3 (with Glue Data Catalog / Apache Iceberg tables), for training and batch scoring |

You can enable online only, offline only, or both. With both, writes to the online store are replicated to the offline store.

### Online vs offline

| Need | Use |
|---|---|
| Real-time endpoint needs the customer's latest 30-day spend in single-digit milliseconds | **Online store** `GetRecord` |
| Build a training dataset across two years of history | **Offline store** queried with Athena or Spark |
| Avoid leaking future values into training | **Point-in-time (time travel) query** on the offline store using event time |

**THE trap:** "Training data accidentally includes feature values computed after the label event." → use **event time** with a **point-in-time correct join** on the offline store. This is the feature-store version of data leakage.

### Ingestion

- **PutRecord API** for streaming writes (for example from a Lambda or Flink app).
- **Batch ingestion** from Data Wrangler, Processing jobs, Spark, or the SDK's `ingest` method.
- **Data Wrangler** can export a flow directly into a feature group.

### Online store options

- **Standard** tier: general low-latency reads.
- **In-memory** tier (ElastiCache-backed): lowest latency for very high throughput. Verify availability and pricing in your Region.
- Online stores support **TTL** (time to live) so stale records expire.

### Discovery and governance

- Feature groups are searchable in SageMaker Studio, which lets teams **reuse** features.
- Access is controlled with IAM; offline store data in S3 can be encrypted with KMS and governed with Lake Formation.

## Question patterns

> *"The same features must be used consistently for training and real-time inference"* → **Feature Store** (online + offline), prevents training/serving skew
> *"Real-time fraud model needs a user's latest features in milliseconds"* → **online store**
> *"Create a training set as features looked on each historical transaction date"* → **offline store, point-in-time query**
> *"Multiple teams keep recomputing the same customer features"* → central **feature groups** for discovery and reuse
> *"Streaming app computes features and must make them available for inference immediately"* → **PutRecord** to the online store

## Pocket card

| Keyword | Answer |
|---|---|
| Training/serving skew | Feature Store |
| Millisecond latest-value lookup | Online store |
| Historical training data | Offline store (S3) |
| No future leakage in history | Point-in-time query on event time |
| Streaming feature writes | PutRecord |
| Expire stale online records | TTL |
| Reuse across teams | Feature group discovery |

## Self-check

1. What two fields must every feature record have?
2. Explain training/serving skew with an example.
3. Why is a point-in-time join needed for training data?

Reviewed: 2026-11-12. Sources: [Feature Store concepts](https://docs.aws.amazon.com/sagemaker/latest/dg/feature-store-concepts.html), [Storage configurations](https://docs.aws.amazon.com/sagemaker/latest/dg/feature-store-storage-configurations.html), [Online store tiers](https://docs.aws.amazon.com/sagemaker/latest/dg/feature-store-storage-configurations-online-store.html).
