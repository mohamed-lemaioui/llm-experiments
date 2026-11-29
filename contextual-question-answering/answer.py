from pprint import pprint

from transformers import pipeline

pipe = pipeline(
    "text-generation",
    model="kurakurai/Luth-LFM2-350M"
)

messages = [
    {
        "role": "user",
        "content": "Contexte : Je travaille chez Hugging Face à Brooklyn. "
                   "Réponds uniquement à partir du contexte. "
                   "Question : Où est-ce que je travaille ?"
    }
]

result = pipe(messages, max_new_tokens=50)

pprint(result, indent=4, width=80, sort_dicts=False)