from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vectostore=None

def loadfile(path: str):
    global vectostore
    if path.endswith('.pdf'):
        loader=PyPDFLoader(path)
    else:
        loader=TextLoader(path, encoding='UTF-8')

    doc=loader.load()
    splitter=RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks=splitter.split_documents(doc)
    vectostore=Chroma.from_documents(chunks, embeddings, persist_directory="./chroma_db")
    return len(chunks)