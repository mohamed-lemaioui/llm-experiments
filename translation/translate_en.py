from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

tokenizer = AutoTokenizer.from_pretrained("Helsinki-NLP/opus-mt-fr-en")
model = AutoModelForSeq2SeqLM.from_pretrained("Helsinki-NLP/opus-mt-fr-en", device_map="auto")

inputs = tokenizer("Ce cours est produit par Hugging Face.", return_tensors="pt").to(model.device)
result = model.generate(**inputs)
print(tokenizer.decode(result[0], skip_special_tokens=True))