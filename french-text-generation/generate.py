from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="kurakurai/Luth-LFM2-350M"
)

messages = [
    {"role": "user", "content": "Explique-moi ce qu'est Linux."}
]

result = generator(messages, max_new_tokens=100)

print(result)