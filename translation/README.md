# French-to-English and French-to-Arabic translation

A local machine translation experiment with MarianMT models from Helsinki-NLP, using Python and Hugging Face Transformers.

## Experimental protocol

Translate the same French sentence into English and Arabic using two specialized models:

- [Helsinki-NLP/opus-mt-fr-en](https://huggingface.co/Helsinki-NLP/opus-mt-fr-en)
- [Helsinki-NLP/opus-mt-fr-ar](https://huggingface.co/Helsinki-NLP/opus-mt-fr-ar)

Source text: Ce cours est produit par Hugging Face.

The scripts load the tokenizer and sequence-to-sequence model directly using AutoTokenizer and AutoModelForSeq2SeqLM, rather than the translation pipeline, which is no longer supported in Transformers v5. See the [migration guide](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#pipelines).

The Arabic script uses the target-language prefix `>>ara<<` for Standard Arabic.

## Observed results

English: This course is produced by Hugging Face.

Arabic:

<p dir="rtl" lang="ar">هذه الدورة من إعداد (هاجينغ فيس).</p>

Both translations preserve the meaning of the source sentence. The Arabic model transliterates the brand name into Arabic script, a common convention for foreign proper names; this is not a translation error. The actual outputs are preserved in the accompanying text files.

## Key observations

- **Direct model inference:** tokenization, generation and decoding are explicitly handled by the scripts, rather than by a pipeline. The tokenizer returns PyTorch tensors, the model generates output token IDs, and decoding converts these IDs into readable text.
- **Device placement:** the initial English run failed because the model was loaded on CUDA while the input tensors remained on the CPU. Moving the tokenized inputs to the model's device using `.to(model.device)` resolved the mismatch in this single-device setup.
- **Right-to-left rendering:** Arabic text was displayed with incorrect visual ordering and disconnected letters in the integrated VS Code terminal. Writing the decoded output to a UTF-8 text file and opening it in the editor resolved the display issue. The terminal rendering problem should not be confused with translation quality or character encoding corruption.
- **Local inference:** both models were downloaded from the Hub and executed locally. No hosted inference API was required.

These observations are based on one sentence per target language and do not constitute a translation quality benchmark. Model revisions are not pinned.

## Reproduce locally

Tested environment: Fedora, Python 3.15.2, with the dependency versions listed in requirements.txt.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python translate_en.py
python translate_ar.py
```

The English script prints its translation to the terminal. The Arabic script writes its translation to traduction_arabe.txt; open it in an editor supporting Arabic shaping and bidirectional text. The original working scripts are preserved.
