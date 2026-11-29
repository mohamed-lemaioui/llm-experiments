# Part-of-speech tagging with MobileBERT

A local token-classification experiment using Python, Hugging Face Transformers and [mrm8488/mobilebert-finetuned-pos](https://huggingface.co/mrm8488/mobilebert-finetuned-pos), a compact English part-of-speech tagging model with approximately 24.6 million parameters.

## Experimental protocol

Identify the grammatical category of each token in the sentence:

```text
This man likes Linux.
```

The model was selected using the Hub's English, token-classification and Transformers filters. The original script uses the token-classification pipeline without aggregation.

## Observed results

| Token returned | Predicted tag | Meaning | Score | Character offsets |
| --- | --- | --- | ---: | --- |
| this | DT | Determiner | 89.42% | 0–4 |
| man | NN | Singular common noun | 98.55% | 5–8 |
| likes | VBZ | Third-person singular present-tense verb | 58.30% | 9–14 |
| linux | NNP | Singular proper noun | 47.35% | 15–20 |
| . | PDT | Predeterminer | 100.00% | 20–21 |

Scores are rounded from the observed terminal output. Offsets are zero-based, with an exclusive end position.

## Key observations

- Unlike sequence-level classification, POS tagging assigns a grammatical label to individual tokens. The pipeline output includes the predicted label (in the entity field), score, token index, decoded token and character offsets.
- The four words receive plausible grammatical tags, but the period is incorrectly classified as a predeterminer (PDT), rather than punctuation.
- The punctuation receives a reported score of 1.0 despite the incorrect label. Conversely, the proper noun receives a score below 50% while its predicted tag is appropriate. A high model score is not proof of correctness or calibrated confidence.
- The returned tokens are lowercase even though the input contains uppercase letters. Character offsets preserve the link to the original text.
- The model weights downloaded successfully (approximately 98.5 MB reported by the download indicator). This is not a measurement of runtime memory consumption. The unauthenticated Hub request warning did not prevent local inference.

This single-sentence test illustrates token classification and a high-confidence error; it does not establish the model's overall accuracy or calibration.

## Reproduce locally

Environment: Fedora, Python 3.15.2, Transformers 5.24.1 and PyTorch 2.15.0.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python tag.py
```

The original script is preserved. Model files are downloaded on the first run and reused from the local cache. The model revision is not pinned, so exact results may vary across revisions or environments.
