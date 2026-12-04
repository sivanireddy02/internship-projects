import json
import os
import random
import re

INPUT_FILE = "dataset/cs_papers.json"
OUTPUT_DIR = "training_data"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "train.jsonl")
NUM_TRAINING_PAPERS = 1000
random.seed(42)
def split_sentences(text):
    sentences = re.split(
        r"(?<=[.!?])\s+",
        text.strip()
    )
    return [
        sentence.strip()
        for sentence in sentences
        if sentence.strip()
    ]

def find_sentences(sentences, keywords):
    matches = []
    for sentence in sentences:
        lower = sentence.lower()
        if any(
            keyword in lower
            for keyword in keywords
        ):
            matches.append(sentence)
    return matches

def create_structured_answer(abstract):
    sentences = split_sentences(abstract)
    def find_first_matching(keywords):
        for sentence in sentences:
            lower = sentence.lower()
            if any(
                keyword in lower
                for keyword in keywords
            ):
                return sentence
        return ""
    problem_keywords = [
        "however",
        "although",
        "despite",
        "existing",
        "previous",
        "remain",
        "remains",
        "challenge",
        "challenging",
        "limitation",
        "lack",
        "gap",
        "difficult",
        "difficulty",
        "problem",
        "issue",
        "cannot",
        "fails"
    ]
    approach_keywords = [
        "we propose",
        "we introduce",
        "we present",
        "we develop",
        "we design",
        "we formulate",
        "we construct",
        "we establish",
        "we develop a",
        "this paper proposes",
        "this paper introduces"
    ]
    contribution_keywords = [
        "we find",
        "we show",
        "we demonstrate",
        "we observe",
        "our results",
        "results show",
        "results demonstrate",
        "experiments show",
        "evaluation shows",
        "evaluation demonstrates",
        "we achieve",
        "outperform",
        "outperforms",
        "improves",
        "improvement"
    ]
    problem = find_first_matching(
        problem_keywords
    )
    approach = find_first_matching(
        approach_keywords
    )
    contribution = find_first_matching(
        contribution_keywords
    )
    if not problem and sentences:
        problem = sentences[0]
    if not approach:
        for sentence in sentences:
            lower = sentence.lower()
            if (
                "using" in lower
                or "based on" in lower
                or "architecture" in lower
                or "framework" in lower
                or "method" in lower
                or "benchmark" in lower
            ):
                approach = sentence
                break
    if not contribution:
        for sentence in sentences:
            lower = sentence.lower()
            if (
                "evaluation" in lower
                or "performance" in lower
                or "results" in lower
                or "outperform" in lower
            ):
                contribution = sentence
                break
    if not approach and len(sentences) > 1:
        approach = sentences[1]
    if not contribution and len(sentences) > 2:
        contribution = sentences[-1]
    answer = (
        "Research problem:\n"
        f"{problem}\n\n"
        "Approach:\n"
        f"{approach}\n\n"
        "Main contribution:\n"
        f"{contribution}"
    )
    return answer

def create_training_data():
    with open(
        INPUT_FILE,
        "r",
        encoding="utf-8"
    ) as f:
        papers = json.load(f)
    papers = [
        paper
        for paper in papers
        if paper.get("title")
        and paper.get("abstract")
    ]
    random.shuffle(papers)
    selected_papers = papers[
        :NUM_TRAINING_PAPERS
    ]
    os.makedirs(
        OUTPUT_DIR,
        exist_ok=True
    )
    examples = []
    for paper in selected_papers:
        title = paper["title"].strip()
        abstract = paper["abstract"].strip()
        categories = paper.get(
            "categories",
            ""
        ).strip()
        structured_answer = (
            create_structured_answer(
                abstract
            )
        )
        examples.append(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": (
                            "Explain the research described "
                            "in this computer science paper. "
                            "Identify the main research problem, "
                            "the approach, and the main contribution.\n\n"
                            f"Paper title: {title}\n"
                            f"Categories: {categories}\n"
                            f"Abstract: {abstract}"
                        )
                    },
                    {
                        "role": "assistant",
                        "content": structured_answer
                    }
                ]
            }
        )
    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as f:
        for example in examples:
            f.write(
                json.dumps(
                    example,
                    ensure_ascii=False
                )
                + "\n"
            )
    print(
        f"Source papers: {len(papers)}"
    )
    print(
        f"Training papers selected: "
        f"{len(selected_papers)}"
    )
    print(
        f"Training examples created: "
        f"{len(examples)}"
    )
    print(
        f"Saved to: {OUTPUT_FILE}"
    )
if __name__ == "__main__":
    create_training_data()