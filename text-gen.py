# Use a pipeline as a high-level helper
from transformers import pipeline

gpt2_pipeline = pipeline("text-generation", model="openai-community/gpt2")
results = gpt2_pipeline("What if AI", max_new_tokens = 3, num_return_sequences = 2)

for result in results:
    print(result['generated_text'])


