import json
import random
import pandas as pd

INPUT_FILE = "dataset/arxiv-metadata-oai-snapshot.json"
OUTPUT_FILE = "dataset/cs_papers.json"
TARGET_CATEGORIES = {
    "cs.AI",
    "cs.CL",
    "cs.LG",
    "cs.CV",
    "cs.IR",
}
MODERN_KEYWORDS = [
    "transformer",
    "language model",
    "large language model",
    "llm",
    "bert",
    "gpt",
    "generative ai",
    "generative",
    "deep learning",
    "neural network",
    "attention",
    "reinforcement learning",
    "computer vision",
    "natural language processing",
    "nlp",
    "multimodal",
    "diffusion",
    "embedding",
    "retrieval augmented",
    "rag",
]
def prepare_cs_dataset(
    max_papers=10000,
    random_seed=42
):
    print("Scanning arXiv metadata...")
    modern_papers = []
    general_papers = []
    with open(
        INPUT_FILE,
        "r",
        encoding="utf-8"
    ) as f:
        for line in f:
            try:
                paper = json.loads(line)
            except json.JSONDecodeError:
                continue
            categories = paper.get(
                "categories",
                ""
            ).split()
            if not any(
                category in TARGET_CATEGORIES
                for category in categories
            ):
                continue
            update_date = paper.get(
                "update_date",
                ""
            )
            if not update_date:
                continue
            if update_date < "2018-01-01":
                continue
            title = paper.get(
                "title",
                ""
            ).replace("\n", " ").strip()
            abstract = paper.get(
                "abstract",
                ""
            ).replace("\n", " ").strip()
            if not title or not abstract:
                continue
            record = {
                "id": paper.get("id", ""),
                "title": title,
                "authors": paper.get("authors", ""),
                "abstract": abstract,
                "categories": " ".join(categories),
                "update_date": update_date
            }
            text = (
                title + " " + abstract
            ).lower()
            is_modern_topic = any(
                keyword in text
                for keyword in MODERN_KEYWORDS
            )
            if is_modern_topic:
                modern_papers.append(record)
            else:
                general_papers.append(record)
    print(
        f"Recent modern-topic papers found: "
        f"{len(modern_papers)}"
    )
    print(
        f"Recent general CS/AI papers found: "
        f"{len(general_papers)}"
    )
    random.seed(random_seed)
    modern_target = min(
        7000,
        len(modern_papers)
    )
    general_target = min(
        max_papers - modern_target,
        len(general_papers)
    )
    selected_modern = random.sample(
        modern_papers,
        modern_target
    )
    selected_general = random.sample(
        general_papers,
        general_target
    )
    papers = (
        selected_modern
        + selected_general
    )
    random.shuffle(papers)
    papers = papers[:max_papers]
    df = pd.DataFrame(papers)
    df = df.drop_duplicates(
        subset=["id"]
    )
    df.to_json(
        OUTPUT_FILE,
        orient="records",
        indent=2,
        force_ascii=False
    )
    print(
        f"Final CS/AI dataset: "
        f"{len(df)} papers"
    )
    print(
        f"Saved to: {OUTPUT_FILE}"
    )
if __name__ == "__main__":
    prepare_cs_dataset()