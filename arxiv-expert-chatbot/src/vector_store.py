import json
import os
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

DATASET_FILE = "dataset/cs_papers.json"
INDEX_DIR = "faiss_index"
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
def create_vector_store():
    with open(DATASET_FILE, "r", encoding="utf-8") as f:
        papers = json.load(f)
    documents = []
    for paper in papers:
        content = f"""
         Title: {paper["title"]}
         Categories: {paper["categories"]}
         Abstract:
         {paper["abstract"]}
        """
        documents.append(
            Document(
                page_content=content,
                metadata={
                    "id": paper["id"],
                    "title": paper["title"],
                    "authors": paper["authors"],
                    "categories": paper["categories"],
                    "update_date": paper["update_date"]
                }
            )
        )
    print(f"Creating vector database for {len(documents)} papers...")
    vector_store = FAISS.from_documents(
        documents,
        embeddings
    )
    vector_store.save_local(INDEX_DIR)
    print("Vector database created successfully.")
def get_vector_store():
    if not os.path.exists(INDEX_DIR):
        return None
    return FAISS.load_local(
        INDEX_DIR,
        embeddings,
        allow_dangerous_deserialization=True
    )
def search_papers(query, k=5):
    vector_store = get_vector_store()
    if vector_store is None:
        return []
    return vector_store.similarity_search(query, k=k)
if __name__ == "__main__":
    create_vector_store()