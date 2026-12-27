
import json
import numpy as np

from sentence_transformers import SentenceTransformer
from text_chunker import extract_text_from_pdf, create_chunks


# Step 1: Load PDF
pages = extract_text_from_pdf("sym.pdf")

# Step 2: Create chunks
chunks = create_chunks(pages)

# Step 3: Load embedding model
print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

# Step 4: Extract text from chunks
texts = [chunk["text"] for chunk in chunks]

# Step 5: Generate embeddings
print("Generating embeddings...")

embeddings = model.encode(
    texts,
    show_progress_bar=True,
    normalize_embeddings=True
)

# Step 6: Save embeddings
np.save("embeddings.npy", embeddings)

# Step 7: Save chunk information
with open("chunks.json", "w", encoding="utf-8") as file:
    json.dump(chunks, file, ensure_ascii=False, indent=2)

print("\nEmbeddings generated successfully!")
print("Total chunks:", len(chunks))
print("Embedding shape:", embeddings.shape)
print("Files saved: embeddings.npy and chunks.json")
