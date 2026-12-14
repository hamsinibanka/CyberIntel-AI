
from sentence_transformers import SentenceTransformer
from pathlib import Path
import faiss
import json

print("Loading cybersecurity knowledge base...")

documents = []

for file in sorted(Path("data").glob("*.txt")):
    print("Reading:", file.name)

    text = file.read_text(encoding="utf-8")

    chunks = [
        chunk.strip()
        for chunk in text.split("\n\n")
        if chunk.strip()
    ]

    documents.extend(chunks)

    print("Records added:", len(chunks))

if not documents:
    raise ValueError("No documents found in data folder")

print("Total documents:", len(documents))

print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Generating embeddings...")

embeddings = model.encode(
    documents,
    normalize_embeddings=True
).astype("float32")

print("Embedding shape:", embeddings.shape)

index = faiss.IndexFlatIP(embeddings.shape[1])
index.add(embeddings)

Path("vector_store").mkdir(exist_ok=True)

faiss.write_index(index, "vector_store/index.faiss")

with open("vector_store/documents.json", "w", encoding="utf-8") as f:
    json.dump(documents, f, indent=4)

print("Total vectors:", index.ntotal)
print("FAISS database created successfully!")
