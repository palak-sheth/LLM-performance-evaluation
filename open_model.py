from transformers import pipeline
import time

pipe=pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
)

question = "Explain RAG (Retrieval-Augmented Generation) in AI in simple words"

start=time.time()
results=pipe(question,max_new_tokens=100)
end=time.time()

print("------open-model------")
print(results[0],["generated_text"])
print(f"Time taken:{end-start:.2f} seconds")