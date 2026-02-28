from transformers import pipeline

# create pipeline

pipe=pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
)

result=pipe("explain machine learning in simple words",max_new_tokens=100)
print(result[0]["generated_text"])
