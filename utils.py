from langchain.text_splitter import CharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from pypdf import PdfReader
from transformers import pipeline

# Load summarizer model (local HuggingFace)
summarizer_model = pipeline("summarization", model="t5-small")


def process_text(text):
    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    chunks = text_splitter.split_text(text)
    
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    knowledgeBase = FAISS.from_texts(chunks, embeddings)

    return knowledgeBase

def summarizer(pdf):
    if pdf is not None:
        pdf_reader = PdfReader(pdf)
        text = "" 
    
        for page in pdf_reader.pages:
            text += page.extract_text() or ""

        # Instead of OpenAI, use HuggingFace summarizer
        summary = summarizer_model(text, max_length=200, min_length=50, do_sample=False)
        return summary[0]["summary_text"]
