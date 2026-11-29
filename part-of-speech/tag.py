from transformers import pipeline

pipe = pipeline("token-classification", model="mrm8488/mobilebert-finetuned-pos")

result = pipe("This man likes Linux.")
print(result)