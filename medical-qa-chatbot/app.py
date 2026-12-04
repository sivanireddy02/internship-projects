import streamlit as st
from src.medical_helper import generate_medical_answer
st.set_page_config(page_title="Medical Q&A Chatbot")
st.title("Medical Q&A Assistant")
if "medical_history" not in st.session_state:
    st.session_state.medical_history = []
if "last_question" not in st.session_state:
    st.session_state.last_question = ""
medical_question = st.text_input("Enter your medical question:")
if medical_question and medical_question != st.session_state.last_question:
    st.session_state.last_question = medical_question
    st.subheader("Answer")
    conversation_history = "\n".join(
        f'{msg["role"].capitalize()}: {msg["content"]}'
        for msg in st.session_state.medical_history
    )
    with st.spinner("Searching MedQuAD..."):
        answer = generate_medical_answer(
            medical_question,
            conversation_history
        )
    st.write(answer)
    st.session_state.medical_history.extend([
        {"role": "user", "content": medical_question},
        {"role": "assistant", "content": answer}
    ])
