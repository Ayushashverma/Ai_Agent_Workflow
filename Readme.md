🤖 Mini Agentic Pipeline

A Python-based AI workflow demonstrating an agentic pipeline that can autonomously retrieve, reason, act, and respond. Built to showcase modular AI-driven orchestration for small-scale knowledge bases (KBs) and tools.

🚀 Key Features

Retriever: Loads 8–20 documents into a FAISS vector store for fast KB searches.

Reasoner: LLM-based decision-making using modular prompts.

Actor: Executes tool actions via CSV lookup.

Controller: Orchestrates the full pipeline and maintains shared state.

UI: Streamlit interface for clean and interactive demo queries.

Step-by-step Logs: Full trace of decisions, tool calls, and retrieval steps.

📂 Repository Structure
mini-agentic-pipeline/
├── app.py                 # Streamlit UI
├── src/
│   ├── retriever.py       # KB loader, splitter, vector store
│   ├── reasoner.py        # LLM reasoning logic
│   ├── actor.py           # CSV tool execution
│   ├── controller.py      # Orchestration logic
│   └── test_pipeline.py   # Runs test queries end-to-end
├── docs/                  # Knowledge base documents (.txt)
├── data/
│   └── prices.csv         # CSV tool data
├── prompts/               # Modular prompts for decision & answer
├── eval/                  # Test queries & evaluation results
├── logs/                  # Run traces
├── requirements.txt       # Dependencies
├── .env.example           # API key template
└── README.md              # Project documentation

⚙️ Installation & Setup
# Clone repository
git clone https://github.com/<your-username>/mini-agentic-pipeline.git
cd mini-agentic-pipeline

# Create virtual environment
python -m venv .venv

# Activate environment
# Windows
.venv\Scripts\activate
# Mac/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure API keys
cp .env.example .env
# Edit .env with your Groq/OpenAI API key
