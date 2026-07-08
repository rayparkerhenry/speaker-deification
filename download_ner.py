# Use a pipeline as a high-level helper
from transformers import pipeline

# Create a NER pipeline with the model "dslim/distilbert-NER"
pipe = pipeline("token-classification", model="dslim/distilbert-NER")

# Define the directory where you want to save the model and tokenizer
save_directory = './ner_model'

# Save the model and tokenizer
pipe.model.save_pretrained(save_directory)
pipe.tokenizer.save_pretrained(save_directory)

print(f"Model and tokenizer saved to {save_directory}")
