import os
import pandas as pd
from dotenv import load_dotenv
from pathlib import Path
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
MEDICAL_DATASET = "dataset/medquad.csv"
MEDICAL_INDEX = "medical_faiss_index"
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
llm = ChatGoogleGenerativeAI(model="gemini-3.6-flash", google_api_key=os.environ["GOOGLE_API_KEY"], temperature=0)
def create_medical_vector_db():
    df = pd.read_csv(
        MEDICAL_DATASET,
        encoding="utf-8"
    )
    documents = []
    for _, row in df.iterrows():
        documents.append(
            Document(
                page_content=row["question"],
                metadata={
                    "answer": row["answer"]
                }
            )
        )
    vectordb = FAISS.from_documents(
        documents=documents,
        embedding=embeddings
    )
    vectordb.save_local(MEDICAL_INDEX)
    print(f"Medical knowledge base created with {len(documents)} records.")
def get_medical_retriever():
    vectordb = FAISS.load_local(
        MEDICAL_INDEX,
        embeddings,
        allow_dangerous_deserialization=True
    )
    return vectordb.as_retriever(
        search_kwargs={"k": 3}
    )
def retrieve_medical_answers(question):
    retriever = get_medical_retriever()
    documents = retriever.invoke(question)
    results = []
    for doc in documents:
        results.append({
            "question": doc.page_content,
            "answer": doc.metadata["answer"]
        })
    return results
def generate_medical_answer(question, conversation_history=""):
    
    retrieval_question = question

    if conversation_history.strip():
        retrieval_prompt = f"""
Rewrite the latest question as a standalone medical question.
Use the most recent relevant medical condition in the conversation
to resolve pronouns such as "it" or "they".
Do not answer the question.
Return only the rewritten question.

Conversation:
{conversation_history}

Latest question: {question}
Standalone question:
"""
        rewritten = llm.invoke([
            HumanMessage(content=retrieval_prompt)
        ])

        if isinstance(rewritten.content, str) and rewritten.content.strip():
            retrieval_question = rewritten.content.strip()

    results = retrieve_medical_answers(retrieval_question)
    print("Rewritten query:", retrieval_question)
    print("Retrieved records:", results[:3])
    results = retrieve_medical_answers(question)
    if not results:
        return "I could not find relevant information in the MedQuAD dataset."
    context = ""
    for result in results:
        context += f"""
Question: {result['question']}
Answer: {result['answer']}
"""
    prompt = f"""
You are a medical Q&A assistant.
Answer the user's question using ONLY the information
provided below.
Do not invent medical facts.
Give a concise and easy-to-understand answer.
If the retrieved information does not adequately answer
the question, say:
"I could not find enough information in the MedQuAD dataset."
MEDQUAD CONTEXT:
{context}
USER QUESTION:
{question}
"""
    response = llm.invoke([HumanMessage(content=prompt)])
    if isinstance(response.content, str):
      return response.content
    if isinstance(response.content, list):
      text_parts = []
      for part in response.content:
        if isinstance(part, dict) and part.get("type") == "text":
            text_parts.append(part.get("text", ""))
      return "\n".join(text_parts)
    return str(response.content)
if __name__ == "__main__":
    results = retrieve_medical_answers(
        "What are the symptoms of diabetes?"
    )
    for result in results:
        print("\nQuestion:", result["question"])
        print("Answer:", result["answer"])