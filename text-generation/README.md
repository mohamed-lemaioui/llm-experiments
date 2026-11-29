# Text generation lab

A local text-generation experiment on Fedora using Python, Hugging Face Transformers and [DistilGPT2](https://huggingface.co/distilgpt2).

## Objective

Explore how generation parameters affect the number and maximum length of sampled text continuations, without training a model or relying on a hosted inference API.

## Experimental protocol

The prompt was kept constant:

> In this course, we will teach you how to

Two configurations were tested:

| Run | num_return_sequences | max_length | do_sample |
| --- | ---: | ---: | --- |
| 1 | 2 | 15 | True |
| 2 | 3 | 30 | True |

The maximum length includes the input prompt and is measured in tokens, not words. Sampling means that results can differ between runs. The script contains the second configuration.

## Observations

The first run produced two continuations, including a repetitive one. The second run produced three longer continuations with different content. Increasing the length limit allows more text to be generated but does not guarantee coherence or quality. This is a qualitative demonstration, not a performance benchmark.

## Run locally

Tested environment: Fedora, Python 3.15.2. Dependency versions are recorded in requirements.txt.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python generate.py
```

The model files are downloaded on the first run and reused from the local Hugging Face cache. Inference runs locally. To use the cached model without contacting the Hub:

```bash
HF_HUB_OFFLINE=1 python generate.py
```

To reproduce the first configuration, set num_return_sequences to 2 and max_length to 15 in generate.py. The script does not fix a random seed or model revision, so exact text outputs are not guaranteed to repeat.
