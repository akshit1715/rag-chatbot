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

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found.")


print("Loading VideoTube documentation...")
loader = TextLoader("README.md", encoding="utf-8")
documents = loader.load()


print("Creating embeddings... (1-2 mins first time)")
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


print("\n🤖 VideoTube RAG Chatbot Ready!")
print("Ask me anything about the VideoTube project.")
print("Type 'quit' to exit.\n")

while True:
    question = input("You: ")
    if question.lower() in ["exit", "quit", "q"]:
        print("Goodbye!")
        break
    answer = chain.invoke(question)
    print(f"\nBot: {answer}\n")