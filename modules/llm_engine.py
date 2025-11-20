
import openai
import os

def get_llm_answer(question, context):
    # Set API key for the older OpenAI SDK
    openai.api_key = os.getenv("OPENAI_API_KEY")

    prompt = f"""You are an expert assistant. 
Use the following document context to answer accurately and clearly.
If unsure, say "I cannot find the information in the document."

Context:
{context}

Question:
{question}

Answer:"""

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )
    return response.choices[0].message["content"].strip()
