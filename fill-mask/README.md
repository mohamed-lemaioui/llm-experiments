# Masked token prediction with BERT

A local fill-mask experiment using Python, Hugging Face Transformers and [google-bert/bert-base-cased](https://huggingface.co/google-bert/bert-base-cased).

## Experimental protocol

Predict the masked token in the following sentence:

```text
This course will teach you all about [MASK] models.
```

The BERT tokenizer uses `[MASK]` as its mask token. The fill-mask pipeline is configured with `top_k=5` to return the five highest-scoring predictions.

## Observed results

| Rank | Predicted token | Score |
| ---: | --- | ---: |
| 1 | role | 25.96% |
| 2 | the | 9.43% |
| 3 | fashion | 3.39% |
| 4 | life | 2.59% |
| 5 | these | 2.31% |

Scores are rounded from the original terminal output. They represent model probabilities for candidate vocabulary tokens at the masked position, not accuracy measurements. Only the five highest-scoring predictions are shown, so their scores do not sum to 100%.

## Key observations

- BERT predicts a masked token using context on both sides of the mask, rather than generating a continuation from left to right.
- The highest-scoring prediction, "role", is grammatically plausible but does not necessarily reflect the intended subject of the sentence. The model was not given additional context about the course.
- Different architectures and tokenizers can use different mask tokens; BERT uses `[MASK]`, whereas some other models use `<mask>`.
- Loading reported four unexpected checkpoint parameters: `bert.pooler.dense.weight`, `bert.pooler.dense.bias`, `cls.seq_relationship.weight` and `cls.seq_relationship.bias`. These belong to components not required by the masked-language-model prediction head in this run. The warning was non-blocking.
- The hosted inference widget requested credits, so the experiment was performed locally instead. The Hub authentication warning concerned download rate limits and did not prevent execution.

This is an exploratory single-sentence experiment, not a benchmark of masked language modeling accuracy.

## Reproduce locally

Environment: Fedora, Python 3.15.2, Transformers 5.24.1 and PyTorch 2.15.0.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python predict.py
```

The original script is preserved. The model files are downloaded on the first run and can be reused from the local cache. The model revision is not pinned, so exact scores are not guaranteed across revisions or environments.
