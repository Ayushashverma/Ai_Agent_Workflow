from retriever import load_documents, split_documents, build_vector_store
from reasoner import reason_decision
from actor import actor_execute

def run_pipeline(query):
    """
    Runs the Mini Agentic Pipeline:
    - Retrieves KB hits
    - Uses reasoner to decide action
    - Executes tool if needed
    - Logs all steps
    Returns: final_answer, log, kb_hits
    """
    # 1️⃣ Load KB and build vector store
    documents = load_documents()
    chunks = split_documents(documents)
    vectorstore = build_vector_store(chunks)

    # 2️⃣ Retrieve top KB hits
    kb_hits = vectorstore.similarity_search(query, k=2)
    kb_hits_simple = [{"id": f"chunk_{i+1}", "text": hit.page_content} for i, hit in enumerate(kb_hits)]

    # 3️⃣ Reasoning step
    decision = reason_decision(query, kb_hits_simple)

    # 4️⃣ Actor executes action
    result, log = actor_execute(decision, query, kb_hits_simple)

    # 5️⃣ Append KB hits info to log for clarity
    if kb_hits_simple:
        log.append(f"Top KB hits retrieved: {len(kb_hits_simple)} chunks")
    else:
        log.append("No KB hits found.")

    # 6️⃣ Return final answer, log, and KB hits for Streamlit UI
    return result, log, kb_hits_simple

# Test the full pipeline
if __name__ == "__main__":
    query = "What is artificial intelligence?"
    result, log, kb_hits = run_pipeline(query)
    print("Final Answer:", result)
    print("\nStep-by-step Log:")
    for l in log:
        print("-", l)
