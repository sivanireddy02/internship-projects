# arXiv Expert Chatbot Using a Trained Language Model

This is an AI-based research assistant project. It is built to help users interact with research-related information through a chatbot. The project includes a Python application, training data and model files that are stored locally. The way the chatbot works depends on the model and inference setup that is set in the source code.

## Project Highlights

- **Research-focused chatbot:** This chatbot allows users to ask questions related to research. It is meant to support tasks like answering questions about papers or finding information.
- **Trained model assets:** The project includes files like the model adapter and tokenizer. These are needed for the model to understand and respond to questions properly.
- **Training data:** There is a JSONL file that contains examples used to train the model. This data helps the model learn how to respond to types of queries.
- **Language-model responses:** The chatbot uses the model and inference code to generate answers. The quality of the answers depends on how the model was trained.
- **Model configuration:** The configuration files include settings for the adapter and tokenizer. These are important for the model to work as expected.
- **Interactive interface:** The application can be accessed using `app.py`. This file acts as the entry point for the chatbot.

## Technology Stack

- Python
- Language model and inference libraries that are configured for the project
- Model adapter and tokenizer files
- Training data in JSONL format
- Streamlit if it is set up in the application
To know exactly which model is being used what inference framework is active. If any external research papers are included it is best to check the files `app.py` `requirements.txt` and `trained_model/adapter_config.json`.

## Project Structure

```
arxiv-expert-chatbot/
├── trained_model/
│   ├── adapter_config.json
│   ├── adapter_model.safetensors
│   ├── chat_template.jinja
│   ├── merges.txt
│   ├── special_tokens_map.json
│   ├── tokenizer_config.json
│   ├── tokenizer.json
│   ├── training_args.bin
│   └── vocab.json
├── training_data/
│   └── train.jsonl
├── app.py
├──.gitignore
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/sivanireddy02/arxiv-expert-chatbot.git
```
2. Go to the project folder:
```bash
cd arxiv-expert-chatbot
```
3. Install the needed libraries:
```bash
pip install -r requirements.txt
```
4. Check the files `app.py` and `trained_model/adapter_config.json`. Make sure the base model, model paths, environment variables and inference settings are correct.

## Usage

If `app.py` is set up to run as a Streamlit application start it with this command:
```bash
streamlit run app.py
```
Then open the URL that appears in the terminal. You can now use the chatbot to ask questions.
The models ability to answer research questions depends on the inference pipeline, the model files and the code that is written in the application.

## Model and Environment Notes

- The `trained_model` folder has adapter and tokenizer files. If the model uses adapters it will also need a base model that matches.
- Make sure all the package versions are compatible with the Python environment and the model libraries.
- If you run into problems, with TensorFlow or Protobuf try using an environment and make sure the versions match what the project needs.
- Always double-check the answers the model gives. It is best to compare them with the research papers or other trusted sources.