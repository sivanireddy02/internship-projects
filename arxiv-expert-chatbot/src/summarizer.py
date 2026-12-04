from src.expert_chat import generate_explanation

def summarize_paper(paper):
    context = f"""
Title: {paper["title"]}
Authors: {paper["authors"]}
Categories: {paper["categories"]}
Abstract:
{paper["abstract"]}
"""
    question = """
Summarize this research paper for a computer science student.

Include:
1. Research problem
2. Main approach or idea
3. Important findings or contribution
4. Why the work is useful

Keep the summary concise and easy to understand.
Only use information available in the paper abstract.
"""
    return generate_explanation(question, context)

if __name__ == "__main__":
    from paper_search import search_research_papers
    query = input("Enter a research topic: ")
    results = search_research_papers(query, k=1)
    if not results:
        print("No paper found.")
        exit()
    paper = results[0]
    print("\nPaper:")
    print(paper["title"])
    print("\nGenerating summary...\n")
    summary = summarize_paper(paper)
    print(summary)