import csv
import os

def actor_execute(decision, query, kb_hits, csv_file="data/prices.csv"):
    """
    Executes the action from Reasoner.
    Returns result and log.
    """
    log = []
    result = None

    log.append(f"Query: {query}")
    log.append(f"Reasoner decision: {decision}")

    if decision["action"] == "kb":
        # Return the first KB hit as answer
        result = kb_hits[0]["text"] if kb_hits else "No KB hits found"
        log.append("Action: Use KB")
    elif decision["action"] == "tool":
        # CSV lookup
        result = csv_lookup(query, csv_file)
        log.append("Action: Use Tool (CSV lookup)")
    else:
        result = "Unknown action"
        log.append("Action: Unknown")

    return result, log

def csv_lookup(query, csv_file):
    """Lookup the query in a CSV file."""
    if not os.path.exists(csv_file):
        return "CSV file not found"

    try:
        with open(csv_file, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["item"].lower() in query.lower():
                    return f"{row['item']} price is {row['price']}"
    except Exception as e:
        return f"CSV lookup error: {str(e)}"

    return "No matching item found"
