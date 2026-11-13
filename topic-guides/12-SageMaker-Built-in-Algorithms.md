# Section 12: SageMaker Built-in Algorithms

## The idea

Built-in algorithms are a toolbox of tested, optimized recipes that run in AWS-managed containers. You bring data in the expected format, set hyperparameters, and start a training job. No algorithm code to write or maintain.

The exam mostly asks **"which algorithm fits this problem?"** Learn the table below as problem → algorithm, plus a few signature details.

## Core concepts

### Tabular data

| Algorithm | Problem | Remember |
|---|---|---|
| **XGBoost** | Classification, regression, ranking | The default strong choice for tabular data; handles missing values; `scale_pos_weight` for imbalance; CSV or libsvm/Parquet |
| **LightGBM**, **CatBoost** | Classification, regression | Gradient boosting alternatives; CatBoost handles categoricals natively |
| **Linear Learner** | Binary/multiclass classification, regression | Fast linear baseline; tunes to optimize a chosen metric (for example, precision at a target recall); normalize inputs |
| **K-Nearest Neighbors (KNN)** | Classification, regression | Distance based; scale features |
| **Factorization Machines** | Classification/regression on **sparse** data | Click prediction, recommendations with sparse user-item features |
| **TabTransformer**, **AutoGluon-Tabular** | Classification, regression | Deep learning on tabular / automatic stacking ensembles |

### Unsupervised

| Algorithm | Problem | Remember |
|---|---|---|
| **K-Means** | Clustering | You choose k (use the elbow method); scale features |
| **Principal Component Analysis (PCA)** | Dimensionality reduction | Regular and randomized modes |
| **Random Cut Forest (RCF)** | Anomaly detection | Assigns an anomaly score; also available in Managed Service for Apache Flink for streams |
| **IP Insights** | Unusual IP address usage per entity | Account takeover, suspicious logins |

### Text

| Algorithm | Problem | Remember |
|---|---|---|
| **BlazingText** | Word2Vec embeddings **or** fast text classification | Two modes: unsupervised Word2Vec, supervised text classification |
| **Sequence-to-Sequence (Seq2Seq)** | Translation, summarization | Input sequence → output sequence |
| **Latent Dirichlet Allocation (LDA)** | Topic modeling | Unsupervised topics from documents |
| **Neural Topic Model (NTM)** | Topic modeling | Neural alternative to LDA |
| **Object2Vec** | Embeddings for pairs of objects | Similarity between sentences, users and items |

### Images

| Algorithm | Problem | Remember |
|---|---|---|
| **Image Classification** (MXNet / TensorFlow) | One label per image | Supports transfer learning from pre-trained weights |
| **Object Detection** | Bounding boxes + labels | Multiple objects per image |
| **Semantic Segmentation** | Label every pixel | Self-driving, medical imaging |

### Time series

| Algorithm | Problem | Remember |
|---|---|---|
| **DeepAR** | Forecasting | Trains one model across **many related time series**; probabilistic forecasts (quantiles); handles cold-start items with related series |
| **AutoGluon-TimeSeries** (through JumpStart / Canvas) | Forecasting | Automatic ensembles |

**THE trap:** "Forecast demand for thousands of related products, including some new products with little history" → **DeepAR** (learns across series). ARIMA-style per-series models struggle here.

**THE trap:** "Anomaly detection" → **Random Cut Forest**. "Unusual login IP for this user" → **IP Insights**. Both detect anomalies, but IP Insights is specifically entity-to-IP behavior.

### Practical notes

- Many built-in algorithms accept **CSV** (label in the first column, no header) and **RecordIO-protobuf**; some accept Parquet, JSON, or image files. Check each algorithm's input format.
- Instance type matters: some are CPU-only, some benefit from GPU (image algorithms, DeepAR), and some support distributed training across instances.
- Built-in algorithms are pulled by **container image URI** for your Region (`sagemaker.image_uris.retrieve`).
- Pre-trained FMs and open models live in **JumpStart**, not in the built-in algorithm list.

## Question patterns

> *"Predict customer churn from 40 tabular features, highest accuracy"* → **XGBoost**
> *"Click-through prediction on very sparse one-hot data"* → **Factorization Machines**
> *"Segment customers with no labels"* → **K-Means**
> *"Find anomalous sensor readings in streaming data"* → **Random Cut Forest**
> *"Detect logins from unusual IP addresses per user"* → **IP Insights**
> *"Classify short text into categories very quickly"* → **BlazingText** (supervised mode)
> *"Discover topics in a large collection of articles"* → **LDA** or **NTM**
> *"Draw boxes around each product on a shelf image"* → **Object Detection**
> *"Label each pixel of a road image"* → **Semantic Segmentation**
> *"Reduce 300 correlated features before training"* → **PCA**

## Pocket card

| Keyword | Answer |
|---|---|
| Tabular, default strong choice | XGBoost |
| Linear baseline, tune for precision/recall | Linear Learner |
| Sparse data, recommendations | Factorization Machines |
| Clustering | K-Means |
| Dimensionality reduction | PCA |
| Anomaly score | Random Cut Forest |
| Suspicious IP per user | IP Insights |
| Word embeddings or fast text classification | BlazingText |
| Translation / summarization | Seq2Seq |
| Topics | LDA / NTM |
| Image label | Image Classification |
| Boxes | Object Detection |
| Pixels | Semantic Segmentation |
| Many related time series | DeepAR |

## Self-check

1. What two modes does BlazingText have?
2. Why is DeepAR good for new products with little history?
3. Which algorithms need feature scaling?

Reviewed: 2026-11-12. Sources: [Built-in algorithms](https://docs.aws.amazon.com/sagemaker/latest/dg/algos.html), [DeepAR](https://docs.aws.amazon.com/sagemaker/latest/dg/deepar.html), [Common data formats](https://docs.aws.amazon.com/sagemaker/latest/dg/cdf-training.html).
