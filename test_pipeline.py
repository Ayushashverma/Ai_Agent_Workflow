from controller import run_pipeline

# 20 test queries (mix of KB and tool queries)
queries = [
    "What is artificial intelligence?",
    "Explain machine learning",
    "Define deep learning",
    "Tell me the price of Laptop",
    "Give me the cost of Smartphone",
    "How do neural networks work?",
    "Price of Tablet",
    "What are chatbots?",
    "Cost of Headphones",
    "Explain autonomous vehicles",
    "Give the price of Smartwatch",
    "Define supervised learning",
    "What is reinforcement learning?",
    "Price of Camera",
    "Explain algorithmic trading",
    "Cost of Monitor",
    "What are cryptocurrencies?",
    "Price of Printer",
    "Describe computer vision",
    "Cost of Keyboard"
]

print("\n===== MINI AGENTIC PIPELINE TEST =====\n")

for i, query in enumerate(queries, 1):
    print(f"\n--- Query {i}: {query} ---")
    
    # Run the full pipeline
    result, log = run_pipeline(query)
    
    print("\nFinal Answer:")
    print(result)
    
    print("\nStep-by-step Log:")
    for step in log:
        print("-", step)
    
    print("\n" + "="*50)

print("\nAll 20 queries executed successfully. ✅")
