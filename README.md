# Zero-shot classification — spelling sensitivity

A local experiment on Fedora using Python, Hugging Face Transformers, and the [facebook/bart-large-mnli](https://huggingface.co/facebook/bart-large-mnli) model.

## Experimental protocol

Classify the sentence `This man likes Linux.` into one of three candidate categories without retraining the model. The labels `war` and `love` remain unchanged; only the spelling of the third label varies.

The original script uses the default model for the `zero-shot-classification` pipeline. During the experiment, Transformers selected `facebook/bart-large-mnli` (displayed revision: `d7645e1`).

## Observed results

| Tested label | Label score | love | war |
| --- | ---: | ---: | ---: |
| softwear | 54.06% | 33.39% | 12.55% |
| softwar | 83.10% | 12.28% | 4.62% |
| software | 98.66% | 0.97% | 0.37% |

The tested label ranks first in all three cases. Its score increases by 44.60 percentage points between the first and last spelling variants.

These scores are normalized across the candidate labels (single-label classification by default), not measures of accuracy. This is an exploratory test using a single sentence and a single model; the findings cannot be generalized to other models on this evidence alone.

## Reproducing the experiment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python exercice_02.py
```

Change the label `softwear` in the script to `softwar`, then to `software`, and run the script after each change. The model is downloaded on the first run and inference takes place locally.

The dependency versions were recorded from the local environment. For more reliable reproduction, explicitly specify the model and its revision in the pipeline, as the default model selection may change.
