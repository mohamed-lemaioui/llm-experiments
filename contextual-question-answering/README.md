# Contextual question answering with a conversational model

A local experiment using Python, Hugging Face Transformers and [Luth-LFM2-350M](https://huggingface.co/kurakurai/Luth-LFM2-350M).

## Compatibility with Transformers v5

An initial attempt to initialize the `question-answering` pipeline failed with a KeyError indicating that the task had been removed. The error recommended using the `text-generation` pipeline with a chat model instead. See the [Transformers v5 migration guide](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#pipelines).

The experiment was adapted without downgrading the installed library. This is generative question answering, not a direct replacement for extractive span prediction.

## Experimental protocol

The model receives a French user message containing a context, an instruction to answer only from that context, and a question:

```text
Contexte : Je travaille chez Hugging Face à Brooklyn. Réponds uniquement à partir du contexte. Question : Où est-ce que je travaille ?
```

Generation is limited to 50 new tokens. The script uses `pprint` to display the full structured response.

## Observed results

Two executions returned the following assistant responses:

- "Vous travaillez chez Hugging Face à Brooklyn."
- "Je travaille chez Hugging Face à Brooklyn."

Both identify the workplace and location stated in the supplied context. The second response preserves the first-person wording rather than adapting it to the conversational perspective.

## Key observations

- The chat pipeline returns a conversation containing the user and assistant messages. Each message has a role and content field; the assistant's content contains the generated answer.
- The answer is generated rather than selected as an exact span from the context. The model can paraphrase, and an instruction to use only the context does not guarantee factual grounding.
- The model was already cached locally and reused without downloading its weights again.
- Missing optional causal_conv1d kernels triggered a fallback to the reference PyTorch implementation. The BPE tokenizer also reported that it ignored the whitespace-cleanup setting. Neither warning prevented inference.
- This single-context experiment does not establish general question-answering accuracy or resistance to hallucinations. No retrieval system or external knowledge base was used.

## Reproduce locally

Environment: Fedora, Python 3.15.2, Transformers 5.24.1 and PyTorch 2.15.0.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python answer.py
```

The original working script is preserved. The model revision and random seed are not pinned, so exact wording may vary between executions.
