# Beginner Banking RAG — Ollama Local Version

This version uses a local AI model through Ollama. No OpenAI API key or API billing is needed.

## Included
- `app.py` — all Python code in one file
- `dataset/banking_customers.csv` — 500 fictional sample records
- `requirements.txt` — Python packages

## Step 1: Install Ollama
1. Download and install Ollama for Windows: https://ollama.com/download
2. Open Ollama.
3. In a new VS Code terminal, download the model:

   `ollama pull llama3.2:3b`

The download needs internet and may take a while. The model then runs locally.

## Step 2: Install Python packages

`py -m pip install -r requirements.txt`

## Step 3: Run the project

`py app.py`

Keep Ollama running in the background. No API key is required.

## Questions to try
- How many customers are there?
- Show the top 5 customers by account balance.
- Show total balance by branch.
- Count customers by account status.
- What is the average balance for Savings and Current accounts?

Type `exit` to stop.

## Where is RAG?
The `knowledge` list stores short notes about the table and banking terms.
`retrieve()` selects notes that share words with your question. The notes are
sent to the local AI model as context. The model generates SQL and DuckDB runs it.

This beginner version uses simple word matching, not embeddings or a vector
database. It is for learning, not production. All customer data is fictional.
Never use confidential bank data.

## Troubleshooting
- If `ollama` is not recognised, close and reopen the terminal after installation.
- If the app cannot connect, open the Ollama application.
- If the model is missing, run `ollama pull llama3.2:3b`.
