from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

tokenizer = AutoTokenizer.from_pretrained("Helsinki-NLP/opus-mt-fr-ar")
model = AutoModelForSeq2SeqLM.from_pretrained("Helsinki-NLP/opus-mt-fr-ar", device_map="auto")

inputs = tokenizer(">>ara<< Ce cours est produit par Hugging Face.", return_tensors="pt").to(model.device)

result = model.generate(**inputs)

translation = tokenizer.decode(result[0], skip_special_tokens=True)

with open("traduction_arabe.txt", "w", encoding="utf-8") as f:
    f.write(translation)