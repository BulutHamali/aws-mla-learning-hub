# Section 09: Embeddings, Vector Stores & RAG Data

## The idea

An **embedding** turns a piece of text or an image into a list of numbers (a vector) so that things with similar meaning land close together. "How do I reset my password?" and "I forgot my login" end up as neighbors, even with no shared words.

**RAG** (Retrieval Augmented Generation) uses this like an open-book exam. Before the FM answers, you search your own documents for the most relevant passages and paste them into the prompt. The model answers from your facts instead of guessing. Most of the work is data preparation: splitting documents into **chunks**, creating embeddings, and storing them in a **vector store** you can search fast.

## Core concepts

### The RAG data pipeline

1. **Collect** documents (S3, web, databases, SharePoint, Confluence).
2. **Parse** them: extract text from PDFs, tables, and images (Textract, or a parser/FM in Bedrock Knowledge Bases).
3. **Chunk** them into passages.
4. **Embed** each chunk with an embedding model (for example, Amazon Titan Text Embeddings or Cohere Embed on Bedrock).
5. **Store** vectors plus the original text and **metadata** in a vector store.
6. **Retrieve** at query time: embed the question, find the nearest chunks, optionally filter by metadata and rerank (see [guide 23](23-RAG-Agents-Production.md)).

### Chunking strategies

| Strategy | How | Use when |
|---|---|---|
| **Fixed-size** | N tokens per chunk with some overlap | Simple, uniform documents |
| **Hierarchical** | Small child chunks for precise search, larger parent chunks returned for context | Long documents where answers need surrounding context |
| **Semantic** | Split where meaning changes (by embedding similarity) | Documents whose topics shift unevenly |
| **No chunking** | Each file is one chunk | Files already short (FAQs) |
| **Custom** (Lambda) | Your own logic | Special formats |

**THE trap:** Chunks too **large** dilute relevance and waste tokens; chunks too **small** lose context. "Answers miss surrounding context" → larger chunks, overlap, or hierarchical chunking. "Retrieved passages are mostly irrelevant text" → smaller or semantic chunks.

**Metadata** (source, date, department, access level) attached to chunks enables **metadata filtering** ("only HR documents from 2026") and helps citations.

### Choosing an embedding model

- Match **modality**: text-only vs multimodal (text + image).
- Match **language** coverage.
- **Vector dimensions**: more dimensions can capture more nuance but cost more storage and search time. Some models let you pick smaller dimensions.
- **Use the same embedding model** for indexing and querying. Changing models means re-embedding everything.

### Vector stores on AWS

| Option | Sweet spot | Notes |
|---|---|---|
| **Amazon OpenSearch Service / OpenSearch Serverless** | Low-latency vector search at scale, hybrid search (keywords + vectors) | A common Bedrock Knowledge Bases vector store; supports metadata filtering |
| **Amazon Aurora PostgreSQL / RDS for PostgreSQL with pgvector** | Team already runs PostgreSQL; vectors next to relational data | SQL joins with business tables |
| **Amazon S3 Vectors** | Very large, cost-sensitive vector storage with sub-second queries; generally available since December 2025 | Lower cost, higher latency than in-memory engines; integrates with Bedrock Knowledge Bases and OpenSearch |
| **Amazon Neptune Analytics** | Graph + vectors (GraphRAG) | Relationship-heavy data |
| **Amazon DocumentDB, MemoryDB** | Vector search alongside existing document or in-memory workloads | Check feature support |
| Third-party (Pinecone, MongoDB Atlas, Redis) | Existing investments | Supported by Bedrock Knowledge Bases |

**THE trap:** "Lowest cost to store billions of vectors; queries are infrequent and sub-second latency is fine" → **S3 Vectors**. "Millisecond latency, hybrid keyword + semantic search" → **OpenSearch**.

### Preparing data for FM customization (task 1.2.9)

| Customization | Data needed |
|---|---|
| **Fine-tuning** | Labeled **prompt → completion** pairs in JSONL |
| **Continued pre-training** | Large amounts of **unlabeled** domain text |
| **Distillation** | Prompts (and optionally responses); a larger teacher model generates responses to train a smaller student |

Clean, deduplicate, remove PII, and validate format before upload to S3 (see [guide 16](16-Bedrock-Foundation-Models.md)).

## Question patterns

> *"Chatbot must answer from 10,000 internal PDFs and stay current as documents change"* → **RAG** with a vector store, not fine-tuning
> *"Retrieved chunks lack the context needed to answer"* → **larger chunks with overlap** or **hierarchical chunking**
> *"Restrict retrieval to documents from the user's department"* → **metadata filtering**
> *"Store vectors next to existing PostgreSQL customer data"* → **pgvector** on Aurora/RDS PostgreSQL
> *"Lowest-cost vector storage at massive scale"* → **S3 Vectors**
> *"Adapt a model to legal vocabulary using millions of unlabeled contracts"* → **continued pre-training** data
> *"Teach the model a specific response format with 2,000 examples"* → **fine-tuning** JSONL prompt/completion pairs

## Pocket card

| Keyword | Answer |
|---|---|
| Meaning as numbers | Embeddings |
| Answer from private, changing docs | RAG |
| Missing context in answers | Bigger chunks / overlap / hierarchical |
| Irrelevant retrieved text | Smaller / semantic chunks |
| Filter by department/date | Metadata filtering |
| Hybrid keyword + vector, low latency | OpenSearch |
| Vectors beside relational data | pgvector (Aurora/RDS PostgreSQL) |
| Cheapest massive vector storage | S3 Vectors |
| Graph + vectors | Neptune Analytics |
| Labeled pairs | Fine-tuning |
| Unlabeled domain text | Continued pre-training |
| Big model teaches small model | Distillation |
| Changed embedding model | Re-embed everything |

## Self-check

1. Why must the query and the documents use the same embedding model?
2. When does hierarchical chunking help?
3. Which customization method uses unlabeled data?

Reviewed: 2026-11-12. Sources: [Bedrock Knowledge Bases chunking](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-chunking.html), [S3 Vectors general availability](https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-s3-vectors-generally-available), [Bedrock model customization](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html).
