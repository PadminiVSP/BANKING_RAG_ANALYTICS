import pandas as pd
import duckdb
import requests

# Load sample banking data
data = pd.read_csv("dataset/banking_customers.csv")

# Create a DuckDB table
db = duckdb.connect()
db.register("banking_data", data)
db.execute("CREATE TABLE customers AS SELECT * FROM banking_data")

# Small knowledge base
knowledge = [
    "The table is called customers.",
    "Customer_ID is the unique customer identifier.",
    "Branch contains the branch name.",
    "Account_Type is Savings or Current.",
    "Account_Balance is the current account balance in rupees.",
    "Monthly_Average_Balance is the monthly average balance in rupees.",
    "Account_Status can be Active, Inactive or Dormant.",
    "CASA includes both Savings and Current accounts.",
    "Total balance is calculated using SUM(Account_Balance).",
    "Branch-wise balance is calculated by grouping by Branch."
]

# Retrieve notes with words matching the question
def retrieve(question):
    question_words = set(question.lower().replace("?", "").split())
    ranked = []
    for note in knowledge:
        note_words = set(note.lower().replace(".", "").split())
        ranked.append((len(question_words & note_words), note))
    ranked.sort(key=lambda item: item[0], reverse=True)
    return "\n".join(note for score, note in ranked[:4] if score > 0)

# Ask the local Ollama model
def ask_ollama(prompt):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "llama3.2:3b", "prompt": prompt, "stream": False},
        timeout=180
    )
    response.raise_for_status()
    return response.json()["response"]

print("\nBANKING RAG ASSISTANT - LOCAL AI")
print("Ask a question about the sample data. Type exit to stop.\n")

while True:
    question = input("Your question: ").strip()
    if question.lower() == "exit":
        break
    if not question:
        print("Please type a question.\n")
        continue

    context = retrieve(question)
    prompt = f"""
You write DuckDB SQL.
Table: customers
Columns: Customer_ID, Customer_Name, Branch, Account_Type,
Account_Balance, Monthly_Average_Balance, Account_Status,
Last_Transaction_Date.

Relevant retrieved notes:
{context}

Question: {question}

Return only one read-only SQL SELECT query. Do not use multiple statements,
data-changing commands, markdown fences or explanations.
"""
    try:
        sql = ask_ollama(prompt).strip()
        sql = sql.replace("```sql", "").replace("```", "").strip()

        if not sql.lower().startswith("select") or ";" in sql.rstrip(";"):
            print("The model did not return a simple SELECT query. Try rephrasing.\n")
            continue

        print("\nRetrieved notes:")
        print(context if context else "No matching note found.")
        print("\nGenerated SQL:")
        print(sql)

        result = db.execute(sql).df()
        print("\nResult:")
        print(result.to_string(index=False))
        print("\n" + "-" * 45 + "\n")

    except requests.exceptions.ConnectionError:
        print("Cannot connect to Ollama. Open the Ollama app and try again.\n")
    except requests.exceptions.HTTPError as error:
        print("Ollama error:", error)
        print("Check that you downloaded the model with: ollama pull llama3.2:3b\n")
    except Exception as error:
        print("Error:", error, "\n")

print("Goodbye!")
