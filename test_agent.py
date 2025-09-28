from retriever import build_vector_store, split_documents, load_documents, get_top_k_hits
from reasoner import reason_decision

# Step 1: Load documents & build vectorstore
docs = load_documents()
chunks = split_documents(docs)
vectorstore = build_vector_store(chunks)

# Step 2: Sample query
query = "What is artificial intelligence?"

# Step 3: Retrieve top KB hits
kb_hits = get_top_k_hits(query, vectorstore, k=2)
print("Top KB hits:", kb_hits)

# Step 4: Reasoner decides what to do
decision = reason_decision(query, kb_hits)
print("Reasoner decision:", decision)
