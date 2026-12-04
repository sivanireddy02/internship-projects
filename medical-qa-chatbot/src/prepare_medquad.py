import os
import xml.etree.ElementTree as ET
import pandas as pd

MEDQUAD_DIR = "MedQuAD"
OUTPUT_FILE = "dataset/medquad.csv"
def extract_medquad():
    records = []
    for root_dir, _, files in os.walk(MEDQUAD_DIR):
        for file in files:
            if not file.endswith(".xml"):
                continue
            file_path = os.path.join(root_dir, file)
            try:
                tree = ET.parse(file_path)
                root = tree.getroot()
                question = ""
                answer = ""
                for elem in root.iter():
                    if elem.tag.lower() == "question":
                        question = " ".join(elem.itertext()).strip()
                    elif elem.tag.lower() == "answer":
                        answer = " ".join(elem.itertext()).strip()
                if question and answer:
                    records.append({
                        "question": question,
                        "answer": answer
                    })
            except Exception as e:
                print(f"Skipping {file}: {e}")
    df = pd.DataFrame(records)
    os.makedirs("dataset", exist_ok=True)
    df.drop_duplicates(
        subset=["question"],
        inplace=True
    )
    df.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8"
    )
    print(f"Total medical Q&A pairs: {len(df)}")
    print(f"Saved to: {OUTPUT_FILE}")
if __name__ == "__main__":
    extract_medquad()