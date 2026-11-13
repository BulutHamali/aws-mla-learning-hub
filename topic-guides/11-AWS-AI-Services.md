# Section 11: AWS AI Services

## The idea

AI services are pre-trained models behind an API. You send an image, a document, or audio; you get back labels, text, or speech. No training, no servers, no ML expertise required. When one of these fits the task, it is almost always the "least operational overhead" answer.

The skill tested is **matching the input and desired output to the right service**, and knowing which ones can be **customized** with your own labeled data.

## Core concepts

| Service | Input → Output | Typical uses | Customization |
|---|---|---|---|
| **Amazon Rekognition** | Images/video → labels, faces, text, unsafe content | Content moderation, object/scene detection, face comparison, PPE detection | **Custom Labels** (train on your images for your own objects) |
| **Amazon Textract** | Scanned documents/PDFs → text, **forms (key-value pairs), tables**, queries | Invoices, receipts (AnalyzeExpense), IDs (AnalyzeID), loan forms | Queries and adapters for specific document layouts |
| **Amazon Comprehend** | Text → sentiment, entities, key phrases, language, PII, topics | Review analysis, ticket routing, PII detection | **Custom classification** and **custom entity recognition** |
| **Amazon Comprehend Medical** | Clinical text → medical entities, PHI, ontology codes (ICD-10-CM, RxNorm) | Clinical notes, medical records | |
| **Amazon Transcribe** | Audio → text | Call transcription, subtitles, speaker labels; PII redaction; **Call Analytics** | **Custom vocabulary**, custom language models |
| **Amazon Translate** | Text → text in another language | Localization, multilingual support | **Custom terminology**, parallel data |
| **Amazon Polly** | Text → lifelike speech | Voice apps, accessibility | Lexicons, SSML |
| **Amazon Lex** | Voice/text → conversational intents and slots | Chatbots, IVR | You define intents; can use Bedrock FMs |
| **Amazon Personalize** | User-item interactions → recommendations | "Recommended for you," personalized ranking, similar items | You train on your interaction data (managed) |
| **AWS HealthLake** | Health data → FHIR data store with medical NLP | Normalize and query health records | |
| **Amazon CodeGuru** | Code → security findings and reviews | Pipeline code scanning (see [guide 26](26-Security.md)) | |
| **Amazon DevOps Guru** | Operational metrics → anomaly insights | Detect operational issues in apps | |

**THE trap:** Textract vs Comprehend. **Textract reads documents** (gets text out of an image or PDF, including tables and forms). **Comprehend understands text** (sentiment, entities). A full pipeline often uses both: Textract → Comprehend.

**THE trap:** Rekognition vs Textract for text. Rekognition detects short text in scenes (signs, license plates). Textract is for **documents**.

### Chaining services

| Requirement | Pipeline |
|---|---|
| Sentiment of customer calls | Transcribe → Comprehend |
| Translate scanned foreign-language forms | Textract → Translate |
| Spoken answer to a typed question in another language | Translate → Polly |
| Multilingual voice bot | Lex + Transcribe/Polly (built in) + Translate |
| Analyze call quality, sentiment, and issues out of the box | Transcribe Call Analytics |

### Human review

For low-confidence predictions that need a person to check them (for example, Textract key-value pairs below a confidence threshold or Rekognition moderation), AWS offers human review workflows. In MLA-C02 this falls under human-in-the-loop evaluation (see [guide 17](17-GenAI-Evaluation.md)).

### Lifecycle notes

Some older AI services are closed to new customers or retired (for example, Amazon Forecast is closed to new customers, and the Lookout services have been discontinued). They are not on the MLA-C02 in-scope list. For forecasting today, consider SageMaker AI (DeepAR, AutoGluon-TimeSeries, Canvas). Verify status on the AWS service pages.

## Question patterns

> *"Extract tables and key-value pairs from scanned loan applications"* → **Textract** (AnalyzeDocument with FORMS and TABLES)
> *"Detect brand logos specific to our company in photos"* → **Rekognition Custom Labels**
> *"Route support tickets into our own 12 categories"* → **Comprehend custom classification**
> *"Transcribe calls with product names the model keeps getting wrong"* → **Transcribe custom vocabulary**
> *"Translate product listings but keep brand names unchanged"* → **Translate custom terminology**
> *"Recommend products based on browsing history, no ML team"* → **Amazon Personalize**
> *"Flag nudity and violence in user uploads"* → **Rekognition content moderation**
> *"Identify medications and conditions in doctors' notes"* → **Comprehend Medical**

## Pocket card

| Keyword | Answer |
|---|---|
| Image/video labels, faces, moderation | Rekognition |
| Your own objects in images | Rekognition Custom Labels |
| Text, forms, tables from documents | Textract |
| Receipts / invoices | Textract AnalyzeExpense |
| Sentiment, entities, key phrases | Comprehend |
| Your own text categories | Comprehend custom classification |
| Medical entities, PHI | Comprehend Medical |
| Speech → text | Transcribe |
| Domain words misheard | Transcribe custom vocabulary |
| Language → language | Translate |
| Keep brand terms | Translate custom terminology |
| Text → speech | Polly |
| Chatbot intents | Lex |
| Recommendations | Personalize |

## Self-check

1. Which two services would you chain to get sentiment from recorded phone calls?
2. When do you need Rekognition Custom Labels instead of standard Rekognition?
3. What does Textract return that plain OCR does not?

Reviewed: 2026-11-12. Sources: [MLA-C02 in-scope services](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/mla-02-in-scope-services.html), [Textract features](https://docs.aws.amazon.com/textract/latest/dg/how-it-works.html), [Comprehend custom classification](https://docs.aws.amazon.com/comprehend/latest/dg/how-document-classification.html).
