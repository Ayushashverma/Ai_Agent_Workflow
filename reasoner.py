import os
from dotenv import load_dotenv
from groq import Groq
import json

# Load API key from .env
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=API_KEY)

def reason_decision(query, kb_hits):
    """
    Input:
        query: string
        kb_hits: list of dicts with 'id' and 'text' (retriever output)
    Output:
        JSON dict with action: 'kb' or 'tool'
    """
    kb_text = "\n".join([f"{h['id']}: {h['text']}" for h in kb_hits])
    prompt = f"""
System: You are a strict decision-making assistant. Output JSON only.
User query: {query}
KB hits: {kb_text}

Analyze the query and knowledge base hits. Respond with JSON in this format:
{{
    "action": "kb" or "tool",
    "tool": null or "specific_tool_name",
    "reason": "explanation of decision",
    "confidence": 0.0-1.0
}}

If the KB hits contain sufficient information to answer the query, use "kb".
If external tools are needed (web search, calculations, etc.), use "tool".
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a decision-making assistant. Output JSON only."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.1,
            max_tokens=200
        )

        text = response.choices[0].message.content  # ✅ Fixed this line
        
        # Try converting LLM output to JSON
        decision = json.loads(text)
        
        # Validate the JSON structure
        if "action" not in decision:
            raise ValueError("Missing 'action' field in response")
            
    except Exception as e:
        print(f"⚠️ Reasoner error: {e}")
        # fallback in case LLM fails or output is invalid
        decision = {
            "action": "kb",
            "tool": None,
            "reason": "fallback heuristic due to error",
            "confidence": 0.5
        }
    return decision

# Test the Reasoner
if __name__ == "__main__":
    sample_query = "What is artificial intelligence?"
    kb_hits = [
        {"id": "chunk_1", "text": "Artificial Intelligence (AI) is the simulation of human intelligence in machines."}
    ]
    decision = reason_decision(sample_query, kb_hits)
    print("Reasoner decision:", decision)