import streamlit as st
from controller import run_pipeline

# --- Page Config ---
st.set_page_config(
    page_title="AI Agentic Workflow Dashboard",
    page_icon="🤖",
    layout="wide",
)

# --- Title & Description ---
st.markdown("""
# 🤖 AI Agentic Workflow Dashboard
**Explore an AI-driven agentic system that:**  
- Retrieves context from a Knowledge Base (KB)  
- Uses an LLM to reason and decide next steps  
- Executes actions via a tool (CSV / API)  
- Logs every step for full transparency
""")

# --- Sidebar Options ---
st.sidebar.header("⚙️ Options")
max_logs = st.sidebar.slider("Max log items to display", 5, 50, 10)

# --- Query Input ---
query = st.text_input("Enter your query here:")

if query:
    with st.spinner("Processing your query..."):
        final_answer, log, kb_hits = run_pipeline(query)

    # --- Layout Columns ---
    col1, col2 = st.columns([2, 1])

    # --- Final Answer Card ---
    with col1:
        st.subheader("✅ Final Answer")
        st.info(final_answer, icon="💡")

    # --- Logs Card ---
    with col2:
        with st.expander("📜 Step-by-Step Log"):
            for i, entry in enumerate(log[:max_logs], 1):
                if "KB" in entry:
                    st.success(f"{i}. {entry}")
                elif "Tool" in entry:
                    st.warning(f"{i}. {entry}")
                else:
                    st.write(f"{i}. {entry}")

    # --- Knowledge Base Hits ---
    st.subheader("📚 Knowledge Base Hits")
    if kb_hits:
        for i, hit in enumerate(kb_hits, 1):
            st.markdown(f"**Chunk {i}:** {hit['text']}")
    else:
        st.write("No KB hits available.")
