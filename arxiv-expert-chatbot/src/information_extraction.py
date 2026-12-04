import re
import spacy

print("Loading NLP model...")
nlp = spacy.load("en_core_web_sm")
print("NLP model loaded successfully.")
def extract_information(paper):
    """
    Extract important research information from an arXiv paper.
    """
    title = paper.get("title", "").strip()
    abstract = paper.get("abstract", "").strip()
    categories = paper.get("categories", "").strip()
    doc = nlp(abstract)
    entities = []
    for ent in doc.ents:
        entity = ent.text.strip()
        if entity and entity not in entities:
            entities.append(entity)
    concepts = []
    ignored_phrases = {
        "this paper",
        "this work",
        "the paper",
        "our work",
        "the method",
        "the proposed method",
        "the approach",
        "this approach",
        "the model",
        "our method",
    }
    for chunk in doc.noun_chunks:
        phrase = chunk.text.strip()
        if len(phrase.split()) < 2:
            continue
        if phrase.lower() in ignored_phrases:
            continue
        if phrase not in concepts:
            concepts.append(phrase)
    sentences = [
        sentence.text.strip()
        for sentence in doc.sents
        if sentence.text.strip()
    ]
    problem_patterns = [
        r"\bproblem\b",
        r"\bchallenge\b",
        r"\bchallenging\b",
        r"\bdifficult\b",
        r"\bdifficulty\b",
        r"\blimitation\b",
        r"\blimitations\b",
        r"\bissue\b",
        r"\bissues\b",
        r"\black\b",
        r"\blacks\b",
        r"\bunable\b",
        r"\bfails?\b",
        r"\bfailure\b",
        r"\bexisting methods\b",
        r"\bexisting approaches\b",
        r"\bexisting models\b",
        r"\bnot sufficient\b",
        r"\bpoor performance\b",
    ]
    problem_sentences = []
    for sentence in sentences:
        if any(
            re.search(pattern, sentence, re.IGNORECASE)
            for pattern in problem_patterns
        ):
            if sentence not in problem_sentences:
                problem_sentences.append(sentence)
    method_patterns = [
        r"\bpropose\b",
        r"\bproposed\b",
        r"\bapproach\b",
        r"\bmethod\b",
        r"\bframework\b",
        r"\bmodel\b",
        r"\balgorithm\b",
        r"\barchitecture\b",
        r"\btechnique\b",
        r"\bdevelop\b",
        r"\bdeveloped\b",
        r"\bintroduce\b",
        r"\bintroduced\b",
        r"\busing\b",
        r"\bapply\b",
        r"\bapplied\b",
    ]
    method_sentences = []
    for sentence in sentences:
        if any(
            re.search(pattern, sentence, re.IGNORECASE)
            for pattern in method_patterns
        ):
            if sentence not in method_sentences:
                method_sentences.append(sentence)
    result_patterns = [
        r"\bresult\b",
        r"\bresults\b",
        r"\bachieve\b",
        r"\bachieved\b",
        r"\bperformance\b",
        r"\bimprove\b",
        r"\bimproved\b",
        r"\bimprovement\b",
        r"\boutperform\b",
        r"\boutperforms\b",
        r"\bsuperior\b",
        r"\bsignificant\b",
        r"\baccuracy\b",
        r"\bdemonstrate\b",
        r"\bdemonstrates\b",
        r"\bshow\b",
        r"\bshows\b",
        r"\bconsistent\b",
        r"\byielding\b",
    ]
    result_sentences = []
    for sentence in sentences:
        if any(
            re.search(pattern, sentence, re.IGNORECASE)
            for pattern in result_patterns
        ):
            if sentence not in result_sentences:
                result_sentences.append(sentence)
    strong_problem_patterns = [
        r"\bproblem\b",
        r"\bchallenge\b",
        r"\bchallenging\b",
        r"\bdifficult\b",
        r"\bdifficulty\b",
        r"\blimitation\b",
        r"\blimitations\b",
        r"\bissue\b",
        r"\bissues\b",
        r"\black\b",
        r"\bunable\b",
        r"\bfails?\b",
        r"\bfailure\b",
        r"\bnot sufficient\b",
    ]
    filtered_problems = []
    for sentence in problem_sentences:
        if any(
            re.search(pattern, sentence, re.IGNORECASE)
            for pattern in strong_problem_patterns
        ):
            filtered_problems.append(sentence)
    problem_sentences = filtered_problems
    meaningful_result_patterns = [
        r"\bresults?\b",
        r"\bachiev",
        r"\bperformance\b",
        r"\bimprov",
        r"\boutperform",
        r"\bsuperior\b",
        r"\bsignificant\b",
        r"\baccuracy\b",
        r"\bdemonstrat",
        r"\bshow",
        r"\bconsistent\b",
        r"\byielding\b",
    ]

    filtered_results = []
    for sentence in result_sentences:
        if any(
            re.search(pattern, sentence, re.IGNORECASE)
            for pattern in meaningful_result_patterns
        ):
            filtered_results.append(sentence)
    result_sentences = filtered_results
    return {
        "title": title,
        "categories": categories,
        "research_problem": problem_sentences[:3],
        "methods": method_sentences[:5],
        "findings": result_sentences[:5],
        "key_concepts": concepts[:15],
        "entities": entities[:15],
    }

if __name__ == "__main__":
    test_paper = {
        "title": "Example Research Paper",
        "categories": "cs.AI cs.LG",
        "abstract": (
            "Existing approaches face difficulty when learning "
            "complex nonlinear models. This paper proposes a new "
            "machine learning method for improving natural language "
            "processing performance. The method uses a transformer "
            "architecture and achieves improved performance on "
            "several benchmark datasets."
        ),
    }
    result = extract_information(test_paper)
    print("\nExtracted Information:\n")
    for key, value in result.items():
        print(f"{key}:")
        print(value)
        print()