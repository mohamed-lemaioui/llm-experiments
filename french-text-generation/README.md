# French conversational text generation

A local inference experiment with [Luth-LFM2-350M](https://huggingface.co/kurakurai/Luth-LFM2-350M), a small French-capable conversational model, using Hugging Face Transformers.

## Protocol

The model was selected using the Hugging Face Hub filters for text generation, French and fewer than one billion parameters. The script passes a chat message with the user role to the text-generation pipeline, with a maximum of 100 newly generated tokens.

Prompt: "Explique-moi ce qu'est Linux."

## Observed output

The following is the actual generated assistant content from the initial run, preserved in French, including the factual error and unfinished sentence.

> Linux est un système d'exploitation open source largement utilisé pour les ordinateurs personnels et embarqués. Voici quelques points clés :
>
> ### Historique
> - **Création** : Linux a été créé en 1991 par Linus Torvalds dans le cadre de son projet FreeBSD. L'objectif initial était de créer un système très réactif et adapté aux environnements embarqués.
> - **Adoption** : Au début, il

## Key observations

- **Local inference:** the model loaded successfully. Its downloaded weights occupied approximately 709 MB, as reported by the download progress indicator. This is not a measurement of runtime RAM consumption.
- **French generation:** the model produced structured, readable French in response to a French instruction. This is a qualitative observation, not a language proficiency benchmark.
- **Hallucination:** the claim that Linux was created as part of a FreeBSD project is false. Linux began as Linus Torvalds's independent project in 1991, in the context of his use of MINIX; the FreeBSD project began in 1993. The stated initial focus on embedded systems is also misleading. See [Torvalds's account of Linux history](https://www.cs.cmu.edu/~awb/linux.history.html) and the [FreeBSD Handbook](https://docs.freebsd.org/en/books/handbook/introduction/).
- **Output truncation:** the response ends mid-sentence, consistent with the configured limit of 100 new tokens. Unlike max_length, max_new_tokens limits newly generated tokens rather than the combined prompt and output.
- **Runtime warnings:** the optional causal_conv1d optimized kernels were unavailable; Transformers fell back to its reference PyTorch implementation. This was non-blocking, but the fallback can be slower. The tokenizer also reported that it ignored clean_up_tokenization_spaces=True for its BPE tokenizer. The unauthenticated Hub request warning concerned download rate limits, not local inference correctness.

A fluent response does not establish factual accuracy. This single-prompt test does not quantify hallucination rates, compare models or benchmark inference performance.

## Reproduce locally

Environment: Fedora, Python 3.15.2, Transformers 5.24.1 and PyTorch 2.15.0.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python generate.py
```

The initial run downloads the model files. Subsequent runs can reuse the cached files. The original script is preserved without changes; no explicit model revision or random seed was pinned, so identical output is not guaranteed.
