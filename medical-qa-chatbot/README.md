# Medical Q&A Chatbot Using MedQuAD and LangChain

A medical question-answering system built with Python, Streamlit, LangChain and a language model. Users can type questions into a simple web interface. The application then pulls information from the MedQuAD medical question-and-answer dataset and creates a short answer using the retrieved context.

## Project Highlights

- **Medical question answering:** Lets users ask about diseases, symptoms and other medical topics that the dataset covers.
- **MedQuAD dataset:** Uses question-and-answer records as the knowledge source.
- **Semantic retrieval:** Uses a retrieval pipeline and a local FAISS index to find medical information.
- **Context-based responses:** Provides retrieved records to the language model so that answers stay grounded in the available information.
- **Insufficient-information handling:** Tells the chatbot to say when the retrieved information does not fully answer a question-answering request.
- **Medical entity processing:** Includes a helper module that handles medical entity processing.
- **Dataset preparation:** Includes a script that prepares the MedQuAD dataset for the application.
- **Interactive interface:** Uses Streamlit to give an interface where users can type medical questions and view answers.

## Technology Stack

- Python
- Streamlit
- LangChain
- MedQuAD dataset
- FAISS vector index
- Sentence Transformers and retrieval components
- Configured language‑model integration

## Project Structure

```text
medical-qa-chatbot/
├── dataset/
│   └── medquad.csv
├── medical_faiss_index/
├── MEDQUAD/
├── src/
│   ├── medical_entities.py
│   ├── medical_helper.py
│   └── prepare_medquad.py
├── app.py
├──.env
├──.gitignore
├── requirements.txt
└── README.md
```

The dataset, retrieval index and supporting files must be available at the locations expected by the application.

## Installation
1. Clone the repository:
```bash
git clone https://github.com/sivanireddy02/medical-qa-chatbot.git
```
2. Go to the project directory:
```bash
cd medical-qa-chatbot
```
3. Install the required dependencies:
```bash
pip install -r requirements.txt
```
4. Configure the required API credentials. Check that the dataset and FAISS index paths match the application configuration. Keep API keys and do not commit them to the repository.

## Usage

1. Make sure the MedQuAD dataset is located at `dataset/medquad.csv`.
2. Ensure that the retrieval index is ready or can be created with the existing setup.
3. Start the Streamlit application:
```bash
streamlit run app.py
```
4. Open the URL displayed in the terminal.
5. Enter a question and review the generated medical question-answering response.
The answer depends on the information in the dataset. How well the retrieved medical records match the medical question-answering request.

## Sample Questions

- What is diabetes?
- What are common symptoms of asthma?
- What information is available about a medical condition?
The exact responses depend on the MedQuAD records and retrieval results.