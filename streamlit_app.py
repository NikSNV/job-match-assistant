import streamlit as st
from database import DocumentDatabase
from app import chat

st.title("🎯 Job Match Assistant")

with st.sidebar:
    st.header("📁 Загрузка документов")

    resume_file = st.file_uploader("Резюме (PDF)", type="pdf", key="resume")
    if resume_file:
        with open("temp_resume.pdf", "wb") as f:
            f.write(resume_file.getbuffer())
        db = DocumentDatabase()
        db.load_pdf("temp_resume.pdf", doc_type="resume")
        st.success("Резюме загружено!")

    vacancy_text = st.text_area("Или вставь текст вакансии:")
    if st.button("Добавить вакансию") and vacancy_text:
        db = DocumentDatabase()
        db.load_text(vacancy_text, doc_type="vacancy")
        st.success("Вакансия добавлена!")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if prompt := st.chat_input("Спроси что-нибудь..."):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        response = chat(prompt)
        st.write(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
