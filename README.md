# LLM Experiments

A collection of hands-on experiments with language models, focusing on local inference, practical NLP tasks and reproducible observations using Python and Hugging Face Transformers.

## Experiments

| Experiment | Model | Focus |
| --- | --- | --- |
| [Zero-shot classification](zero-shot-classification/) | BART (MNLI) | Sensitivity of classification scores to candidate label spelling |
| [Text generation](text-generation/) | DistilGPT2 | Sampling, sequence count and token length limits |
| [French conversational text generation](french-text-generation/) | Luth-LFM2-350M | French inference, factual hallucination and token limits |
| [Masked token prediction](fill-mask/) | BERT base cased | Contextual token prediction and top-k scores |
| [Part-of-speech tagging](part-of-speech/) | MobileBERT | Token-level grammatical classification and high-confidence errors |
| [Contextual question answering](contextual-question-answering/) | Luth-LFM2-350M | Transformers v5 migration and context-based generative answers |
| [Text summarization](summarization/) | Luth-LFM2-350M | Summary fidelity and instruction-following limitations |
| [Machine translation](translation/) | MarianMT (OPUS-MT) | Direct inference, CPU/GPU device placement and Arabic RTL rendering |

Each experiment includes its own source code, documentation and dependency versions. See the individual README files for the experimental protocol, local setup and limitations.

The experiments were conducted on Fedora and use locally executed models rather than hosted inference APIs. Results are exploratory and are not intended as comprehensive model benchmarks.
