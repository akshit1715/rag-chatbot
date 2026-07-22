import streamlit as st
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(page_title="VideoTube RAG Chatbot", page_icon="🤖", layout="centered")

st.title("🤖 VideoTube RAG Chatbot")
st.caption("Ask me anything about the VideoTube project — powered by RAG + Groq's LLaMA 3.1")

def get_groq_key():
    # Local dev: reads from .env via load_dotenv() above
    key = os.getenv("GROQ_API_KEY")
    if key:
        return key
    # Deployed on Streamlit Cloud: reads from secrets.toml (only exists there)
    try:
        return st.secrets["GROQ_API_KEY"]
    except (FileNotFoundError, KeyError):
        return None

@st.cache_resource
def build_chain():
    GROQ_API_KEY = get_groq_key()
    if not GROQ_API_KEY:
        st.error("GROQ_API_KEY not found. Check your .env file locally, or Secrets on Streamlit Cloud.")
        st.stop()
    os.environ["GROQ_API_KEY"] = GROQ_API_KEY

    loader = TextLoader("README.md", encoding="utf-8")
    documents = loader.load()

    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vectorstore = Chroma.from_documents(documents, embeddings)
    retriever = vectorstore.as_retriever()

    llm = ChatGroq(model_name="llama-3.1-8b-instant", temperature=0)

    prompt = ChatPromptTemplate.from_template("""
Answer the question based on the context below about VideoTube project.

Context: {context}

Question: {question}

Answer:""")

    chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    return chain

chain = build_chain()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if question := st.chat_input("Ask about VideoTube..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = chain.invoke(question)
        st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})