"""
pgvector demo — MLH Global Hack Week: Data challenge
"Implement AI-Powered Vector Search with pgvector"

WHAT THIS DOES:
1. Connects to a Tiger Cloud Postgres database
2. Enables the pgvector extension
3. Creates a table with a vector column
4. Generates simple embeddings for a handful of sample sentences
   (no external API needed — uses a small deterministic hashing
   function so this runs with zero extra setup)
5. Runs a similarity search and prints the closest matches

SETUP:
1. pip install psycopg2-binary
2. Set your own Tiger Cloud connection string in DATABASE_URL
3. Run: python3 pgvector_demo.py
"""

import psycopg2
import hashlib
import re

# ---- Set your own Tiger Cloud connection string here ----
DATABASE_URL = "postgresql://username:password@host:port/dbname?sslmode=require"

EMBEDDING_DIM = 16  # small on purpose, just for a clean demo

def simple_embedding(text: str) -> list[float]:
    """
    A tiny deterministic 'embedding' function — no ML model needed.
    Real projects would use OpenAI/Cohere/sentence-transformers here,
    but this is enough to prove vector search actually works.
    """
    words = re.findall(r"\w+", text.lower())
    vec = [0.0] * EMBEDDING_DIM
    for word in words:
        h = int(hashlib.md5(word.encode()).hexdigest(), 16)
        idx = h % EMBEDDING_DIM
        vec[idx] += 1.0
    # normalize so vectors are comparable
    norm = sum(v * v for v in vec) ** 0.5
    if norm > 0:
        vec = [v / norm for v in vec]
    return vec

def vec_to_pgvector(vec: list[float]) -> str:
    return "[" + ",".join(f"{v:.6f}" for v in vec) + "]"

sample_docs = [
    "Building a personal website with Three.js and WebGL",
    "Using AI to give feedback on college application essays",
    "Setting up a Postgres database with vector search",
    "Training a robot to navigate a maze with sensors",
    "Deploying a static site with GitHub Pages",
]

def main():
    conn = psycopg2.connect(DATABASE_URL)
    conn.autocommit = True
    cur = conn.cursor()

    print("→ Enabling pgvector extension...")
    cur.execute("CREATE EXTENSION IF NOT EXISTS vector;")

    print("→ Creating table...")
    cur.execute(f"""
        DROP TABLE IF EXISTS embeddings;
        CREATE TABLE embeddings (
            id SERIAL PRIMARY KEY,
            content TEXT,
            embedding VECTOR({EMBEDDING_DIM})
        );
    """)

    print("→ Inserting sample documents with embeddings...")
    for doc in sample_docs:
        vec = simple_embedding(doc)
        cur.execute(
            "INSERT INTO embeddings (content, embedding) VALUES (%s, %s)",
            (doc, vec_to_pgvector(vec))
        )

    print("→ Running similarity search...\n")
    query_text = "AI project for a hackathon"
    query_vec = vec_to_pgvector(simple_embedding(query_text))

    cur.execute(
        """
        SELECT content, embedding <-> %s AS distance
        FROM embeddings
        ORDER BY distance ASC
        LIMIT 3;
        """,
        (query_vec,)
    )

    print(f'Query: "{query_text}"')
    print("Closest matches:")
    for content, distance in cur.fetchall():
        print(f"  distance={distance:.4f}  →  {content}")

    cur.close()
    conn.close()

if __name__ == "__main__":
    main()
