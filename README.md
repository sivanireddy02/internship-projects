\# Internship Projects



This repo contains three Generative AI and LLM projects that I've done as part of my internship training.



\## Projects



\### 1. Customer Service Chatbot

A generative AI chatbot which answers customer queries via FAQ based semantic search and Google Gemini.



\*\*Key Features\*\*

\- Semantic search via Sentence Transformers and FAISS.

\- Context aware question answering using LangChain and Google Gemini.

\- Sentiment analysis using VADER.

\- Multilingual support.

\- Image-based question answering.

\- Streamlit interface.



\*\*Technologies:\*\* Python, Streamlit, LangChain, Google Gemini, FAISS, Sentence Transformers, VADER.



\*\*Project Folder:\*\* `customer-service-chatbot/`



\### 2. Medical Q\&A Chatbot

An AI powered medical Q\&A system that pulls the relevant information from the MedQuAD dataset and then uses Google Gemini to generate a human readable response.



\*\*Key Features\*\*

\- Medical knowledge retrieval via FAISS.

\- Semantic search using Sentence Transformers.

\- MedQuAD dataset integration.

\- Context aware answer generation via LangChain and Google Gemini.

\- Streamlit interface.



\*\*Technologies:\*\* Python, Streamlit, LangChain, Google Gemini, FAISS, Sentence Transformers, Pandas.



\*\*Project Folder:\*\* `medical-qa-chatbot/`



\### 3. arXiv Expert Chatbot

An AI powered research assistant to help you explore and understand arxiv papers.



\*\*Key Features\*\*

\- Search and retrieval of research papers.

\- Research information extraction.

\- Paper summarization.

\- Vector-based information retrieval.

\- AI generated explanations using a hosted Hugging Face model.

\- Research-focused question answering.



\*\*Technologies:\*\* Python, Streamlit, Hugging Face, LangChain, FAISS, NLP



\*\*Project Folder:\*\* `arxiv-expert-chatbot/`



\## Repository Structure



```text

internship-projects/

│

├── customer-service-chatbot/

│   ├── src/

│   ├── dataset/

│   ├── README.md

│   └── requirements.txt

│

├── medical-qa-chatbot/

│   ├── src/

│   ├── dataset/

│   ├── MedQuAD/

│   ├── README.md

│   └── requirements.txt

│

├── arxiv-expert-chatbot/

│   ├── src/

│   ├── training\_data/

│   ├── app.py

│   ├── README.md

│   └── requirements.txt

│

├── README.md

└── .gitignore

```



\## Setup



1\. Clone this repository.

2\. Open the folder of the project you wish to run.

3\. Install the dependencies listed in that project's requirements.txt file.

4\. Configure the required API keys in a local .env file.

5\. Run the relevant Streamlit app.



Each project has its own README with further details.



\## Security



\- API keys and secrets are not part of this repo.

\- Set up your own API keys via environment variables.

\- Virtual environments and temporary Python files are excluded.



\## Author



Developed as part of the internship training.

