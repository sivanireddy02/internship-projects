
from src.langchain_helper import embeddings, vectordb_file_path
from langchain_community.vectorstores import FAISS

vectordb = FAISS.load_local(
    vectordb_file_path,
    embeddings,
    allow_dangerous_deserialization=True
)

question = "thank you"

docs = vectordb.similarity_search(question, k=3)

print("\nRetrieved FAQ documents:\n")

for i, doc in enumerate(docs, start=1):
    print(f"--- Result {i} ---")
    print(doc.page_content)
    print()
