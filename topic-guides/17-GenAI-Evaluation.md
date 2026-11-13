# Section 17: Generative AI Evaluation

## The idea

Grading a classifier is like grading a multiple-choice test: the answer is right or wrong. Grading generated text is like grading an essay: many different answers can be good. So GenAI evaluation uses a mix of **automatic scores** (compare to a reference answer), **AI graders** (another model scores the answer with a rubric), and **human reviewers**. For RAG, you grade two things separately: did we **retrieve** the right passages, and did the model **use them faithfully**?

## Core concepts

### Classic NLP metrics (task 2.3.8)

| Metric | Measures | Use for | Limit |
|---|---|---|---|
| **BLEU** | Overlap of word sequences (n-grams) with a reference, precision-oriented | **Machine translation** | Misses valid paraphrases |
| **ROUGE** (ROUGE-N, ROUGE-L) | Overlap with a reference, recall-oriented | **Summarization** | Same paraphrase blindness |
| **BERTScore** | Similarity of contextual embeddings between output and reference | Meaning-level match, paraphrase-tolerant | Needs a reference; heavier to compute |
| **Semantic similarity** (cosine of embeddings) | How close two texts are in meaning | Comparing answers to references, deduplication | Similar meaning ≠ correct |
| **Perplexity** | How surprised a language model is by text | Comparing language models during training | Not a measure of usefulness |
| **Exact match / F1 (token)** | Strict overlap | Short factual QA | Harsh on wording |

**Memory hook:** **B**LEU for **B**ilingual (translation), **R**OUGE for **R**ecaps (summaries), **BERT**Score for meaning.

### LLM-as-a-judge (task 2.3.9)

A strong model scores responses using a rubric: correctness, completeness, helpfulness, faithfulness, harmfulness, style. It scales better than humans and handles open-ended answers. Risks: judge bias (preferring longer answers or its own style), inconsistency. Mitigate with clear rubrics, calibrating against human labels, and spot checks.

### Human evaluation (task 2.3.7)

- Needed for subjective quality, brand voice, safety review, and to calibrate automatic metrics.
- **Bedrock model evaluation** supports human evaluation jobs with your own team (or an AWS-managed team) rating or comparing responses.
- **SageMaker Ground Truth** can build custom human review and preference-ranking tasks (for example, data for RLHF).
- Human-in-the-loop in production: route low-confidence or high-risk outputs to a reviewer before release.

### Amazon Bedrock evaluations

| Evaluation type | What it does |
|---|---|
| **Automatic (programmatic) model evaluation** | Built-in metrics such as accuracy, robustness, toxicity on built-in or your own prompt datasets |
| **Model evaluation with LLM-as-a-judge** | A judge model scores responses on quality and responsible-AI metrics |
| **Human evaluation** | Your workforce rates or compares responses |
| **RAG / Knowledge Base evaluation** | Scores **retrieval** (context relevance, context coverage) and **retrieve-and-generate** quality (correctness, completeness, faithfulness, citation quality, harmfulness) |

Use these to **compare FMs or prompts on your own data** before choosing (task 2.1.1) and to monitor quality over time (task 4.1.6). Track prompt versions and runs with **Bedrock Prompt Management** and **MLflow on SageMaker AI** (task 2.3.1).

### Evaluating RAG systems (task 2.3.10)

| Stage | Question | Example metrics |
|---|---|---|
| Retrieval | Did we fetch the right chunks? | Context relevance, context recall/coverage, precision at K, hit rate |
| Generation | Did the answer stick to the retrieved facts? | **Faithfulness / groundedness** (no hallucination), answer relevance, correctness |
| End to end | Did the user get a correct, complete, cited answer? | Correctness, completeness, citation precision |

**THE trap:** "RAG answers are wrong even though the right document exists in the knowledge base" → evaluate **retrieval** first (chunking, embeddings, top K, reranking, metadata filters). If retrieval is good but answers still drift, look at the **prompt** and **faithfulness**, and consider the contextual grounding check in Guardrails.

### Evaluating fairness and safety in GenAI

- Toxicity and harmful content rates (Bedrock evaluation metrics, Guardrails).
- Bias probes: compare outputs across demographic variations of the same prompt.
- Robustness: does the answer survive typos and paraphrasing?

## Question patterns

> *"Evaluate machine translation quality against reference translations"* → **BLEU**
> *"Evaluate summary quality against reference summaries"* → **ROUGE**
> *"Reference answers are worded differently but mean the same thing"* → **BERTScore** or semantic similarity
> *"Score thousands of open-ended chatbot answers on helpfulness without human labelers"* → **LLM-as-a-judge** (Bedrock evaluations)
> *"Brand team must approve tone of generated marketing copy"* → **human evaluation**
> *"Measure whether a RAG system retrieves relevant passages"* → **Bedrock Knowledge Base evaluation, retrieval metrics**
> *"Answers contain claims not found in the source documents"* → measure **faithfulness/groundedness**; add a grounding check
> *"Pick between three FMs for a summarization use case"* → run a **Bedrock model evaluation** on your own dataset

## Pocket card

| Keyword | Answer |
|---|---|
| Translation quality | BLEU |
| Summary quality | ROUGE |
| Meaning-level similarity | BERTScore / semantic similarity |
| Open-ended quality at scale | LLM-as-a-judge |
| Subjective / brand / safety approval | Human evaluation |
| Compare FMs on your data | Bedrock model evaluation |
| Retrieval quality | Context relevance / coverage |
| Answer sticks to sources | Faithfulness / groundedness |
| Language model fit during training | Perplexity |
| Track prompt versions | Bedrock Prompt Management |
| Track experiments | MLflow on SageMaker AI |

## Self-check

1. Why do BLEU and ROUGE undervalue a good paraphrase?
2. What two stages do you evaluate separately in RAG?
3. Name two risks of LLM-as-a-judge and one mitigation.

Reviewed: 2026-11-12. Sources: [Bedrock evaluations](https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html), [Knowledge Base evaluation](https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation-kb.html), [MLA-C02 domain 2](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain2.html).
