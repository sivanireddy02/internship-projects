import os
from pathlib import Path
from dotenv import load_dotenv
from huggingface_hub import InferenceClient
PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")
HF_TOKEN = os.environ.get("HF_TOKEN")
if not HF_TOKEN:
    raise RuntimeError(
        "HF_TOKEN is not set. Please set the Hugging Face token "
        "in .env file or PowerShell before starting the chatbot."
    )
client = InferenceClient(
    token=HF_TOKEN
)
MODEL_NAME = "Qwen/Qwen2.5-7B-Instruct"
print("Loading hosted open-source LLM...")
print("Expert Chat LLM ready.")

def generate_explanation(question, context, history=None):
    history_text = ""

    if history:
        for item in history[-2:]:
            history_text += f"""
Previous user question:
{item["question"]}

Previous assistant answer:
{item["answer"]}
"""

    prompt = f"""
You are an expert Computer Science research assistant.

Answer the user's question using the retrieved arXiv research information.

USER QUESTION:
{question}

RETRIEVED RESEARCH INFORMATION:
{context}

PREVIOUS CONVERSATION:
{history_text}

Instructions:
- Answer the user's current question directly.
- Use the retrieved research information when relevant.
- Use previous conversation only for understanding follow-up questions.
- Explain complex Computer Science concepts clearly.
- Do not invent research findings or citations.
- If the retrieved information is insufficient, clearly say so.
- Keep the answer focused and concise.

Answer:
"""

    response = client.chat_completion(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=350,
        temperature=0.2
    )
    return response.choices[0].message.content.strip()