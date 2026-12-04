import spacy
nlp = spacy.load("en_core_web_sm")
MEDICAL_TERMS = {
    "diseases": [
        "diabetes",
        "asthma",
        "cancer",
        "pneumonia",
        "covid-19",
        "hypertension",
        "arthritis",
        "migraine",
        "malaria",
        "dengue",
        "influenza",
        "heart disease",
        "heart failure",
        "kidney disease"
    ],
    "symptoms": [
        "fever",
        "cough",
        "headache",
        "fatigue",
        "nausea",
        "vomiting",
        "dizziness",
        "pain",
        "shortness of breath",
        "chest pain",
        "sore throat",
        "abdominal pain"
    ],
    "treatments": [
        "antibiotics",
        "insulin",
        "chemotherapy",
        "radiation therapy",
        "surgery",
        "vaccination",
        "physical therapy",
        "medication",
        "inhaler"
    ]
}
def extract_medical_entities(text):
    text = text.lower()
    entities = {
        "diseases": [],
        "symptoms": [],
        "treatments": []
    }
    for category, terms in MEDICAL_TERMS.items():
        for term in terms:
            if term in text:
                entities[category].append(term)
    return entities
def get_medical_entities(text):
    return extract_medical_entities(text)
if __name__ == "__main__":
    question = input("Enter a medical question: ")
    entities = extract_medical_entities(question)
    print("\nMedical Entities:")
    print("Diseases:", entities["diseases"])
    print("Symptoms:", entities["symptoms"])
    print("Treatments:", entities["treatments"])