from transformers import pipeline

generator = pipeline("text-generation", model="distilgpt2")

result = generator(
    "In this course, we will teach you how to",
    num_return_sequences=3,
    max_length=30,
    max_new_tokens=None,
    do_sample=True
)

for sequence in result:
    print(sequence["generated_text"])
print("-" * 50)