"""
Simple demo of embeddings with malaria/mosquito example
"""
import numpy as np
from ml.embeddings import generate_embeddings

sentences = [
    "Malaria is transmitted by infected mosquitoes.",
    "Mosquitoes spread malaria parasites to humans.",
    "The stock market experienced a significant decline."
]

print("🧪 DocuMind Embeddings Demo\n")
print("Sample Sentences:")
for i, sentence in enumerate(sentences, 1):
    print(f"  {i}. {sentence}")

print("\n⚙️  Generating embeddings...")

# Convert sentences into numerical vectors
embeddings = generate_embeddings(sentences)

print(f"✅ Embedding shape: {embeddings.shape}")
print(f"   (3 sentences × 384 dimensions)\n")

# Compare the first two sentences (both about malaria/mosquitoes)
similarity_1_2 = np.dot(embeddings[0], embeddings[1])
print(f"📊 Semantic Similarity Scores:\n")
print(f"   Sentence 1 ↔ Sentence 2 (malaria topics): {similarity_1_2:.4f}")

# Compare sentence 1 with sentence 3 (different topics)
similarity_1_3 = np.dot(embeddings[0], embeddings[2])
print(f"   Sentence 1 ↔ Sentence 3 (different topics): {similarity_1_3:.4f}")

# Compare sentence 2 with sentence 3
similarity_2_3 = np.dot(embeddings[1], embeddings[2])
print(f"   Sentence 2 ↔ Sentence 3 (different topics): {similarity_2_3:.4f}")

print("\n💡 Insight:")
print(f"   The first two sentences are highly similar ({similarity_1_2:.4f})")
print(f"   because they discuss the same topic (malaria transmission).")
print(f"   The stock market sentence has low similarity to the others.")
print("\n✨ Demo completed!")
