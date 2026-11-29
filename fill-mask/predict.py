from transformers import pipeline

unmasker = pipeline("fill-mask", model="google-bert/bert-base-cased")

result = unmasker(
    "This course will teach you all about [MASK] models.",
    top_k=5
)

print(result)