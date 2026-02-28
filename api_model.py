import os
import time
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Create OpenAI client (it automatically reads OPENAI_API_KEY)
client=OpenAI()

question = "Explain RAG (Retrieval-Augmented Generation) in AI in simple words"

start=time.time()

response=client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role":"user","content":question
        }
    ]
)

end = time.time()

print("------ API Model Output ------")
print(response.choices[0].message.content)
print(f"Time taken: {end - start:.2f} seconds")