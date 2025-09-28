# retriever_setup.py
import os
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings

# Load API keys if needed later
load_dotenv()

# 1️⃣ Load all documents from docs/ folder
def load_documents(path="docs"):
    docs = []
    for file in os.listdir(path):
        if file.endswith(".txt"):
            loader = TextLoader(os.path.join(path, file))
            docs.extend(loader.load())
    return docs

# 2️⃣ Split text into chunks
def split_documents(documents):
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    return text_splitter.split_documents(documents)

# 3️⃣ Build FAISS vector store
def build_vector_store(chunks):
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorstore = FAISS.from_documents(chunks, embeddings)
    return vectorstore

# 4️⃣ Retrieve top-k hits with similarity scores
def get_top_k_hits(query, vectorstore, k=3):
    """
    Returns a list of dicts: {'id': ..., 'text': ..., 'score': ...}
    """
    results = vectorstore.similarity_search_with_score(query, k=k)
    hits = [{"id": f"chunk_{i+1}", "text": r[0].page_content, "score": r[1]} for i, r in enumerate(results)]
    return hits

# 5️⃣ Test retrieval
if __name__ == "__main__":
    # Ensure you have query-specific docs in docs/ folder
    # Example: tablet.txt -> "Tablet price is 20000", laptop.txt -> "Laptop price is 55000"
    print("🔄 Loading documents...")
    documents = load_documents()
    print(f"✅ Loaded {len(documents)} documents")

    print("🔄 Splitting documents...")
    chunks = split_documents(documents)
    print(f"✅ Split into {len(chunks)} chunks")

    print("🔄 Building FAISS index...")
    vectorstore = build_vector_store(chunks)

    # Example queries
    queries = ["Price of Tablet", "Price of Laptop", "Price of Smartphone"]
    for query in queries:
        print(f"\n🔍 Query: {query}")
        hits = get_top_k_hits(query, vectorstore, k=2)
        for h in hits:
            print(f"{h['id']} (score {h['score']:.4f}): {h['text']}")
