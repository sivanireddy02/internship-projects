import json
import re
from src.vector_store import search_papers

DATASET_FILE = "dataset/cs_papers.json"
def load_papers():
    with open(DATASET_FILE, "r", encoding="utf-8") as f:
        return json.load(f)
def keyword_score(query, paper):
    title = paper.get("title", "").lower()
    abstract = paper.get("abstract", "").lower()
    categories = paper.get("categories", "").lower()
    query = query.lower().strip()
    query_words = re.findall(
        r"\b[a-zA-Z]{3,}\b",
        query
    )
    if not query_words:
        return 0
    score = 0
    if query in title:
        score += 30
    if query in abstract:
        score += 15
    for word in query_words:
        if word in title:
            score += 10
        if word in abstract:
            score += 2
        if word in categories:
            score += 1
    title_words = set(
        re.findall(r"\b[a-zA-Z]{3,}\b", title)
    )
    for word in query_words:
        if word in title_words:
            score += 8
    return score
def search_research_papers(query, k=5):
    papers = load_papers()
    documents = search_papers(
        query,
        k=20
    )
    candidate_ids = {
        doc.metadata.get("id")
        for doc in documents
    }
    candidates = []
    for paper in papers:
        if paper.get("id") in candidate_ids:
            score = keyword_score(
                query,
                paper
            )
            candidates.append(
                {
                    "id": paper.get("id"),
                    "title": paper.get("title", ""),
                    "authors": paper.get("authors", ""),
                    "categories": paper.get("categories", ""),
                    "abstract": paper.get("abstract", ""),
                    "score": score
                }
            )
    query_candidates = []
    for paper in papers:
        score = keyword_score(
            query,
            paper
        )
        if score > 0:
            query_candidates.append(
                {
                    "id": paper.get("id"),
                    "title": paper.get("title", ""),
                    "authors": paper.get("authors", ""),
                    "categories": paper.get("categories", ""),
                    "abstract": paper.get("abstract", ""),
                    "score": score
                }
            )
    combined = {}
    for paper in candidates:
        combined[paper["id"]] = paper
    for paper in query_candidates:
        paper_id = paper["id"]
        if paper_id in combined:
            combined[paper_id]["score"] += paper["score"] + 5
        else:
            combined[paper_id] = paper
    results = list(combined.values())
    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )
    return results[:k]

if __name__ == "__main__":
    query = input(
        "Enter a research topic: "
    )
    results = search_research_papers(
        query
    )
    print("\nRelevant Papers:\n")
    for i, result in enumerate(
        results,
        1
    ):
        print(
            f"{i}. {result['title']}"
        )
        print(
            f"Authors: {result['authors']}"
        )
        print(
            f"Categories: {result['categories']}"
        )
        print(
            f"Score: {result['score']}"
        )
        print(
            f"Abstract:\n"
            f"{result['abstract'][:500]}..."
        )
        print("-" * 80)