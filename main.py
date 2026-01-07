import os
import fitz  # PyMuPDF
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import Chroma
from fastapi import FastAPI
from langchain.chains import RetrievalQA
from pydantic import BaseModel
from langchain.text_splitter import RecursiveCharacterTextSplitter

load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

app = FastAPI(title="News PDF RAG Bot")

def extract_text_from_pdf(file_path):
    doc = fitz.open(file_path)
    return "".join(page.get_text() for page in doc)

def extract_category_tables_with_headings(text):
    lines = text.splitlines()
    all_tables = []
    headings = []
    capture = False
    table_buffer = []
    for i, line in enumerate(lines):
        line = line.strip()
        if "News Category Number of Articles" in line:
            for j in range(i-2, i):
                if lines[j].strip():
                    headings.append(lines[j].strip())
                    break  
            capture = True
            continue

        # rows
        if capture:
            if line == "":
                if table_buffer:
                    all_tables.append(table_buffer)
                    table_buffer = []
                capture = False
                continue
            table_buffer.append(line)

    if table_buffer:
        all_tables.append(table_buffer)

    summary = "Extracted Category Tables Summary\n\n"
    for i, table in enumerate(all_tables):
        heading = headings[i] if i < len(headings) else f"Table {i+1}"
        summary += f"📁 {heading}:\n"
        for row in table:
            summary += f"- {row}\n"
        summary += "\n"

    return summary.strip()


def chunk_text(text, chunk_size=800, overlap=150):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=overlap,
        separators=["\n\n", "\n", ".", " ", ""],
    )
    return splitter.split_text(text)

embedding_model = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
def store_vectors(chunks, collection_name="news-pdf-rag"):
    return Chroma.from_texts(texts=chunks, embedding=embedding_model, collection_name=collection_name)

llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0.2)

def build_qa_chain(vectorstore):
    retriever = vectorstore.as_retriever(search_type="mmr", search_kwargs={"k": 6})
    return RetrievalQA.from_chain_type(llm=llm, retriever=retriever, chain_type="stuff")

pdf_path = "news_dataset.pdf" 
print(" Loading and processing PDF...")
text = extract_text_from_pdf(pdf_path)
category_info = extract_category_tables_with_headings(text)  
chunks = chunk_text(text)
chunks.insert(0, category_info)  
vectorstore = store_vectors(chunks)
qa_chain = build_qa_chain(vectorstore)
print(" Ready to serve questions!")

class QueryRequest(BaseModel):
    question: str

@app.post("/news_query")
def query_news(request: QueryRequest):
    answer = qa_chain.invoke(request.question)
    return {"response": answer}

"""
sample questions:
What are the metadata fields available for each news article?
What period does the dataset cover?
Why was HuffPost chosen as the data source?
How many total headlines are in the dataset?
Which categories have the most articles?
Which had the fewest articles?"
What is the purpose of the News Category Dataset?
"""
