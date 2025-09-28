📘 README.md
🤖 Mini Agentic Pipeline

This project implements a Mini Agentic Pipeline designed to demonstrate an AI-driven workflow that can:

Retrieve relevant context from a small knowledge base (KB).

Use an LLM-based reasoner to decide the next step.

Execute an action via a tool (CSV lookup).

Produce a final answer with a step-by-step trace/log.

It was built as part of a 3-day assignment to evaluate self-learning, design, and implementation skills.

🚀 Features

📚 Retriever: Loads 8–20 documents into a vector store (FAISS).

🧠 Reasoner: LLM-based decision-making using modular prompts.

🛠 Actor: Executes actions via CSV lookup (prices.csv).

🕹 Controller: Orchestrates pipeline and maintains shared state.

🖥 Streamlit UI: Clean and interactive interface for demo queries.

📝 Step-by-step logs: Every decision, tool call, and retrieval trace recorded.


📂 Repository Structure
mini-agentic-pipeline/
├── app.py                 # Streamlit UI
├── src/
│   ├── retriever.py       # KB loader, splitter, vector store
│   ├── reasoner.py        # LLM reasoning logic
│   ├── actor.py           # CSV tool execution
│   ├── controller.py      # Orchestration logic
│   └── test_pipeline.py   # Runs test queries end-to-end
├── docs/                  # KB documents (8–20 .txt files)
│   ├── doc01.txt
│   └── ...
├── data/
│   └── prices.csv         # Tool data for price lookup
├── prompts/
│   ├── decision_v1.txt    # Decision prompt template
│   └── answer_v1.txt      # Answer generation prompt
├── eval/
│   ├── test_queries.txt   # 20 test queries
│   └── test_results.csv   # Results with latency and quality
├── logs/
│   └── run_sample.json    # Example full trace logs
├── requirements.txt       # Dependencies
├── .env.example           # API key template
└── README.md              # This file

⚙️ Installation & Setup
# Clone repo
git clone https://github.com/<your-username>/mini-agentic-pipeline.git
cd mini-agentic-pipeline

# Create virtual environment
python -m venv .venv
# Activate it
source .venv/bin/activate   # Mac/Linux
.venv\Scripts\activate      # Windows

# Install dependencies
pip install -r requirements.txt

# Configure API keys
cp .env.example .env
# (Edit .env with your Groq/OpenAI API key if used)

# Build index from docs
python src/retriever.py

▶️ How to Run
Run Demo Queries (CLI)
python src/test_pipeline.py

Run UI
streamlit run app.py

🔎 Example Queries

The system supports both KB-based and tool-based queries.

✅ KB Examples:

What is Artificial Intelligence?

How does machine learning work?

Applications of AI in healthcare.

✅ Tool Examples (CSV lookup):

Tell me the price of Laptop.

Give me the cost of Smartphone.

Compare prices of two smartphones and suggest the cheaper one.

📊 Evaluation

Documents in KB: 12 .txt files

Test Queries: 20 queries (eval/test_queries.txt)

Logs: Full traces available in logs/

Latency Report: Stored in eval/test_results.csv

Sample Result (from test_results.csv)
Query	Decision Used	Final Answer	Tool Latency (s)	Retrieval Latency (s)	Quality	Notes
What is AI?	KB	AI definition	-	0.12	Good	From KB
Price of Laptop	Tool	45000	0.03	0.08	Good	From CS

💡 Design Decisions

Retriever: FAISS vector store with HuggingFace embeddings (all-MiniLM-L6-v2).

Reasoner: Prompt-based decision module (modular prompts in prompts/).

Actor: CSV lookup simulating product prices.

Controller: Central orchestrator ensuring step-by-step logging.

UI: Streamlit for professional, simple demo interface.

⚠️ Known Limitations

LLM reasoning sometimes defaults to KB when API is unavailable.

CSV lookup is basic — no real-time API.

Latency depends on embedding model size and environment.

📌 Next Steps

Replace CSV tool with REST API or web search.

Improve reasoning prompts (decision_v2).

Add ranking & scoring for KB hits.

Explore multiple actors (weather API, finance API).