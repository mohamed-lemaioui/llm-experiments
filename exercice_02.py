from transformers import pipeline

classifier = pipeline("zero-shot-classification")

result = classifier(
    "This man likes Linux.",
    candidate_labels=["war", "softwear", "love"]
)

print(result)