# Section 13: SageMaker AI Training

## The idea

A SageMaker AI training job is a rental workshop that appears only while you work. You say: "here is my code, here is my data in S3, give me four GPU machines." SageMaker AI starts the instances, pulls the container, copies or streams the data, runs your code, saves the model artifact (`model.tar.gz`) to S3, and shuts everything down. You pay only for the seconds the job ran.

The exam tests **how you package code**, **how you make training faster**, and **how you make it cheaper**.

## Core concepts

### Three ways to bring code

| Approach | You provide | Use when |
|---|---|---|
| **Built-in algorithm** | Data + hyperparameters | A built-in fits (see [guide 12](12-SageMaker-Built-in-Algorithms.md)) |
| **Script mode** | A training script for a supported framework (PyTorch, TensorFlow, scikit-learn, XGBoost, Hugging Face); AWS provides the container | Most custom training; easiest path for your own code |
| **Bring your own container (BYOC)** | A Docker image in Amazon ECR that follows SageMaker AI conventions | Unsupported frameworks, special system libraries, full control |

**THE trap:** "Data scientist has a working PyTorch script and wants to train on SageMaker AI with the least effort" → **script mode** with the PyTorch estimator. BYOC is more work and only needed when the framework containers do not fit. You can also **extend** an AWS framework container with extra libraries instead of building from scratch.

### Training job anatomy

- Input channels (`train`, `validation`) from S3, EFS, or FSx for Lustre, mounted under `/opt/ml/input/data/<channel>`.
- Hyperparameters passed as arguments.
- Model output written to `/opt/ml/model` and uploaded to S3 as `model.tar.gz`.
- Logs and metrics to CloudWatch; metric definitions (regex) let SageMaker AI parse metrics from logs for tuning.
- An **execution role** grants the job access to S3, ECR, KMS, and CloudWatch (see [guide 26](26-Security.md)).

### Making training faster

| Technique | What it does |
|---|---|
| **Bigger or better instance** | GPU (P, G families) or AWS Trainium (Trn) for deep learning; more memory for large data |
| **Distributed data parallel** | Copies the model on each GPU, splits the data; SageMaker AI distributed data parallel library or PyTorch DDP/FSDP |
| **Model parallel** | Splits a model too big for one GPU across GPUs |
| **Faster data input** | FastFile/Pipe mode, FSx for Lustre (see [guide 02](02-Data-Storage-Formats.md)) |
| **Early stopping** | Stop when validation metric stops improving |
| **Mixed precision** | FP16/BF16 math on supporting GPUs |
| **Warm pools** | Keep instances alive between jobs so repeated experiments skip startup |
| **SageMaker HyperPod** | Persistent, resilient clusters for very large, long-running FM training |

**THE trap:** "Model does not fit in one GPU's memory" → **model parallelism** (or sharded data parallel like FSDP). "Dataset is huge but the model fits" → **data parallelism**.

### Making training cheaper

| Technique | Notes |
|---|---|
| **Managed Spot Training** | Uses spare EC2 capacity at a large discount; can be interrupted. Set `use_spot_instances=True`, `max_wait` ≥ `max_run`, and **checkpoint to S3** so the job resumes instead of restarting |
| **Checkpointing** | Write checkpoints to `/opt/ml/checkpoints`, synced to S3 |
| **Right-size instances** | Watch GPU/CPU utilization in CloudWatch; Debugger profiling reports bottlenecks |
| **Early stopping** | Stops wasted epochs |
| **SageMaker Savings Plans** | Commit to steady usage for a discount (see [guide 25](25-Cost-Performance.md)) |

**THE trap:** "Use Spot to cut training cost for a 10-hour job without losing progress" → **Managed Spot Training + checkpointing**. Spot without checkpoints restarts from zero after an interruption.

### Other training features to recognize

- **Incremental training**: start from an existing model artifact (supported by some built-ins and any custom code).
- **Local mode**: run the SageMaker SDK job on your notebook machine to debug quickly before paying for instances.
- **SageMaker Debugger**: rules that detect vanishing gradients, overfitting, loss not decreasing, and system bottlenecks (see [guide 18](18-Experiments-Explainability-Registry.md)).
- **Training compiler / optimized containers**: AWS-maintained deep learning containers are tuned for AWS hardware.
- **Network isolation and VPC mode** for training jobs (see [guide 21](21-Containers-IaC-VPC.md)).

## Question patterns

> *"Existing TensorFlow script; run on SageMaker AI with minimal changes"* → **script mode** (TensorFlow estimator)
> *"Framework not supported; needs custom C++ libraries"* → **BYOC** in ECR
> *"Reduce training cost by up to ~90%; job can tolerate interruption"* → **Managed Spot Training** with **checkpoints**
> *"Training a 70B-parameter model that doesn't fit in GPU memory"* → **model parallel / sharded data parallel** (or HyperPod for long runs)
> *"Data scientists run many short experiments and wait for instance startup each time"* → **warm pools**
> *"Debug the training script quickly before using cloud instances"* → **local mode**
> *"Job is slow because GPUs are idle waiting on data"* → **faster input (FastFile/FSx)**, more data-loader workers

## Pocket card

| Keyword | Answer |
|---|---|
| Your script, supported framework | Script mode |
| Unsupported framework / custom OS libs | BYOC (ECR) |
| Add a library to AWS container | Extend the framework container |
| Cheap training, interruptible | Managed Spot Training |
| Resume after Spot interruption | Checkpoints to S3 |
| Big data, model fits | Data parallel |
| Model too big for one GPU | Model parallel / sharded |
| Repeated short jobs, slow startup | Warm pools |
| Debug before cloud | Local mode |
| Stop when no improvement | Early stopping |
| Model artifact location | `model.tar.gz` in S3 |
| Long, resilient FM training cluster | SageMaker HyperPod |

## Self-check

1. What happens to a Spot training job without checkpoints when it is interrupted?
2. When do you choose BYOC over script mode?
3. What is the difference between data and model parallelism?

Reviewed: 2026-11-12. Sources: [Managed Spot Training](https://docs.aws.amazon.com/sagemaker/latest/dg/model-managed-spot-training.html), [Distributed training](https://docs.aws.amazon.com/sagemaker/latest/dg/distributed-training.html), [Warm pools](https://docs.aws.amazon.com/sagemaker/latest/dg/train-warm-pools.html).
