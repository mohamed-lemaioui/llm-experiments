# French text summarization with a conversational model

A local experiment using Python, Hugging Face Transformers and [Luth-LFM2-350M](https://huggingface.co/kurakurai/Luth-LFM2-350M).

## Experimental protocol

The model receives a French passage about engineering education in the United States, China and India, with an instruction to summarize it in two sentences. The input passage comes from the [Hugging Face LLM course, chapter 1, section 3](https://huggingface.co/learn/llm-course/fr/chapter1/3#r%C3%A9sum%C3%A9).

The original script uses the text-generation pipeline with a chat message and a maximum of 150 newly generated tokens. This approach accommodates the removal of the dedicated summarization pipeline in Transformers v5; see the [migration guide](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#pipelines).

## Observed output

The following is the generated summary transcribed from the terminal:

> Au cours des dernières années, l'ingénierie traditionnelle américaine a vu son nombre de diplômés diminuer, tandis que les programmes d'études d'ingénierie se concentrent davantage sur les sciences de l'ingénieur. Cependant, cette évolution ne compromet pas l'infrastructure et l'environnement, mais plutôt réduit la demande pour des sujets plus complexes, comme les questions liées à l'infrastructure et l'environnement. Les pays industriels comme la Chine et l'Inde continuent de bénéficier d'une forte demande en ingénierie, malgré la baisse de la formation de diplômés.

## Key observations

- **Partial success:** the summary captures the decline in traditional engineering graduates in the United States and the shift toward engineering sciences.
- **Instruction following:** the model produces three sentences instead of the requested two.
- **Semantic distortion:** the source describes declining educational offerings in infrastructure and environmental engineering and a greater emphasis on high technology. The generated summary changes this into a claim about demand and introduces the unsupported assertion that infrastructure and the environment are not compromised.
- **Omission and unsupported claims:** the summary omits the source's comparison of China and India graduating six and eight times as many traditional engineers as the United States, respectively. Its reference to a decline in graduate training alongside China and India is not supported by the source's account of those countries.
- **Local inference:** the cached model loads without downloading the weights again. The optional causal_conv1d kernel fallback and BPE whitespace-cleanup warnings remain non-blocking.

The experiment demonstrates that successful inference does not guarantee faithful summarization or compliance with formatting instructions. This is a qualitative assessment against the supplied passage, not a verification of the passage's historical statistics or a general model benchmark.

## Reproduce locally

Environment: Fedora, Python 3.15.2, Transformers 5.24.1 and PyTorch 2.15.0.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python summarize.py
```

The original script is preserved. The model revision and random seed are not pinned, so the generated wording may differ between executions.
