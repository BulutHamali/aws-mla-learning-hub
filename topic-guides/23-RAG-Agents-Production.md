# Section 23: RAG & Agents in Production

## The idea

[Guide 09](09-Embeddings-RAG-Data.md) prepared the library. This guide is about running it every day. A **knowledge base** is the librarian who finds the right pages for each question. An **agent** is an assistant who can not only look things up but also take actions: check an order, file a ticket, call an API, and decide the next step. In production, both need the same things as any service: configuration, scaling, versioning, monitoring, and permissions.

## Core concepts

### Amazon Bedrock Knowledge Bases (task 3.2.7)

A managed RAG pipeline. As of 2026-11-12 the docs describe two types: a **managed knowledge base** (recommended; Bedrock handles ingestion, indexing, storage, and retrieval, with connectors, document-level permission filtering through access control lists, smart parsing, and agentic retrieval for multi-hop questions) and a **customer-managed knowledge base** (you choose and operate the vector store and pipeline settings). The steps are the same either way:

1. **Data source**: S3, web crawler, Confluence, SharePoint, Google Drive, OneDrive, or custom connectors; structured data sources (Redshift) via natural-language-to-SQL.
2. **Parsing**: default text parsing, or FM-based / Bedrock Data Automation parsing for complex PDFs, tables, and images.
3. **Chunking**: fixed, hierarchical, semantic, none, or custom Lambda.
4. **Embedding model** and **vector store** (OpenSearch Serverless, Aurora PostgreSQL, S3 Vectors, Neptune Analytics, and third-party stores).
5. **Sync** (ingestion job) to index new or changed documents.

APIs:
- **Retrieve**: returns relevant chunks; you build the prompt yourself.
- **RetrieveAndGenerate**: retrieves, prompts the FM, and returns an answer **with citations**.

### Retrieval tuning (tasks 2.2.9, 3.1.8, 3.2.8)

| Lever | Effect |
|---|---|
| **Number of results (top K)** | More context vs more noise and tokens |
| **Hybrid search** (semantic + keyword) | Better for exact terms, product codes, names |
| **Metadata filtering** | Restrict by department, date, access level |
| **Document-level permissions** (managed knowledge bases) | Filter results by the source system's access control lists |
| **Reranking** (reranker model) | Re-orders retrieved chunks by relevance before generation |
| **Query reformulation / decomposition** | Breaks complex questions into sub-queries |
| **Chunking and embedding model choice** | Usually the biggest quality levers |

**THE trap:** "Users search for exact part numbers and semantic search misses them" → **hybrid search**. "Relevant chunk is retrieved but ranked 8th and dropped" → **reranking** or larger top K.

### Keeping knowledge fresh (task 3.3.11)

- Schedule or event-trigger **ingestion jobs** (EventBridge on S3 changes → start sync).
- Re-embed everything if you change the embedding model.
- Monitor sync failures and document counts.
- This is the RAG equivalent of retraining: no model weights change.

### Agents

| Option | What it is | Use when |
|---|---|---|
| **Amazon Bedrock Agents** (now **Agents Classic**) | Managed agent: instructions + **action groups** (Lambda functions or API schemas) + knowledge bases; handles orchestration, session memory, and return of control. **Closed to new sign-ups and in maintenance mode**; existing users can keep using it | You may still see it in exam scenarios and existing systems |
| **Multi-agent collaboration** (Agents Classic) | A supervisor agent delegates to specialist agents | Complex tasks split by domain |
| **Strands Agents SDK** | AWS open-source SDK for code-defined agents | AWS's recommended starting point for new agents, deployed on AgentCore |
| **Amazon Bedrock AgentCore** | Building blocks to deploy and operate agents built with **any framework** (Strands Agents, LangGraph, CrewAI, and others) and any model: **Runtime** (serverless, session isolation), **Memory** (short- and long-term), **Gateway** (turn APIs and Lambda into tools, MCP support), **Identity** (agent auth to tools), **Code Interpreter**, **Browser**, **Observability**, plus newer pieces such as **Policy** (rules on what tools an agent may call) and **Evaluations** | Production agents needing framework freedom, isolation, long sessions, enterprise auth |
| **Bedrock Flows** | Visual or API-defined workflows linking prompts, knowledge bases, agents, and logic | Deterministic multi-step GenAI flows |

Agent communication protocols (task 3.1.6): the **Model Context Protocol (MCP)** standardizes how agents discover and call tools; agent-to-agent (A2A) protocols let agents talk to each other. AgentCore Gateway can expose tools over MCP.

**State management** (task 3.2.9): session state (current conversation), short-term memory (recent turns), long-term memory (user preferences, summaries) through AgentCore Memory or Bedrock Agents memory, or your own DynamoDB store.

**THE trap:** "Agent framework is LangGraph (or Strands) and the team needs serverless hosting with session isolation and built-in observability" → **AgentCore Runtime** (+ Observability). For brand-new agents, AWS now points to Strands Agents and AgentCore rather than Agents Classic.

Lifecycle note (checked 2026-11-12): the Bedrock Agents page says new sign-ups are closed and the service is in maintenance mode. Exam items written before this change may still describe action groups, aliases, and multi-agent collaboration, so know those concepts.

### Versioning and deployment of agents and prompts (tasks 3.3.7, 3.3.8)

- **Bedrock Prompt Management**: prompt templates with variables, model and inference settings, **versions**; reference a version from code or Flows.
- **Bedrock Agents (Classic)**: working draft → **versions** (immutable snapshots) → **aliases** pointing to a version. Shift an alias to deploy or roll back.
- Automate with CI/CD: test prompts and agents against an evaluation set (see [guide 17](17-GenAI-Evaluation.md)) before moving the alias.

**THE trap:** "Roll back an agent to the previous behavior instantly" → **point the alias back to the previous version**.

## Question patterns

> *"Managed RAG with source citations, minimal code"* → **Knowledge Bases RetrieveAndGenerate**
> *"Need retrieved chunks to build a custom prompt"* → **Retrieve API**
> *"Answers miss exact SKU matches"* → **hybrid search**
> *"Users must only retrieve documents they're allowed to see"* → **document-level permission filtering** (managed knowledge base) or **metadata filtering** by access attributes
> *"Documents in S3 update daily; answers must reflect changes"* → scheduled/event-driven **sync (ingestion job)**
> *"Chatbot must look up order status via an internal API"* → **agent action group** (Lambda / OpenAPI schema)
> *"Deploy a custom-framework agent with isolated sessions and long-term memory"* → **AgentCore Runtime + Memory**
> *"Expose existing REST APIs as tools for agents via MCP"* → **AgentCore Gateway**
> *"Version and roll back prompt templates"* → **Bedrock Prompt Management**

## Pocket card

| Keyword | Answer |
|---|---|
| Managed RAG | Bedrock Knowledge Bases |
| Answer + citations | RetrieveAndGenerate |
| Just chunks | Retrieve |
| Exact terms missed | Hybrid search |
| Better ordering of chunks | Reranking |
| Per-user/department filtering | Metadata filters |
| Refresh knowledge | Ingestion job (sync) |
| Agent calls APIs | Action groups |
| Supervisor + specialists | Multi-agent collaboration |
| Any framework, serverless agent hosting | AgentCore Runtime |
| Agent memory | AgentCore Memory / Agents memory |
| APIs as MCP tools | AgentCore Gateway |
| Agent tracing | AgentCore Observability |
| Deterministic GenAI workflow | Bedrock Flows |
| Prompt versions | Prompt Management |
| Agent rollback | Alias → previous version |

## Self-check

1. What is the difference between Retrieve and RetrieveAndGenerate?
2. Why would you choose AgentCore over Bedrock Agents?
3. How do agent versions and aliases enable rollback?

Reviewed: 2026-11-12. Sources: [Bedrock Knowledge Bases](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html), [Bedrock Agents](https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html), [Amazon Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html), [Prompt Management](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management.html).
