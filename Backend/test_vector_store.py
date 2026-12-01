"""
Test FAISS vector store with malaria example
"""
from ml.embeddings import generate_embeddings
from ml.vector_store import DocumentSearch

print("🧪 Testing FAISS Vector Store\n")

# Sample document chunks
chunks = [
    {
        "page": 1,
        "text": "Malaria is transmitted through infected female Anopheles mosquitoes."
    },
    {
        "page": 2,
        "text": "The human immune system protects the body against infections."
    },
    {
        "page": 3,
        "text": "Mosquito bites can transmit malaria parasites to humans."
    }
]

print("📄 Document Chunks:")
for i, chunk in enumerate(chunks, 1):
    print(f"  {i}. Page {chunk['page']}: {chunk['text'][:50]}...")

# Initialize search engine
search_engine = DocumentSearch()

# Convert document chunks into embeddings
print("\n⚙️  Generating embeddings...")
texts = [chunk["text"] for chunk in chunks]
embeddings = generate_embeddings(texts)
print(f"✅ Generated {len(embeddings)} embeddings (shape: {embeddings.shape})")

# Build the search index
print("\n🔧 Building FAISS index...")
search_engine.build_index(chunks, embeddings)

# Get index stats
stats = search_engine.get_stats()
print(f"📊 Index Stats:")
print(f"  Status: {stats['status']}")
print(f"  Total chunks: {stats['total_chunks']}")
print(f"  Dimensions: {stats['dimension']}")
print(f"  Index type: {stats['index_type']}")

# Search using a question
print("\n🔍 Testing Search:")
question = "How do humans get malaria?"
print(f"  Question: \"{question}\"")

print("\n  Generating query embedding...")
question_embedding = generate_embeddings([question])

print("  Searching FAISS index...")
results = search_engine.search(question_embedding, top_k=3)

print(f"\n📊 Top {len(results)} Results:\n")
for i, result in enumerate(results, 1):
    print(f"  {i}. Page {result['page']} | Similarity: {result['score']:.4f}")
    print(f"     \"{result['text']}\"")
    print()

# Additional test: Different query
print("\n🔍 Additional Test:")
question2 = "What protects humans from disease?"
print(f"  Question: \"{question2}\"")

question2_embedding = generate_embeddings([question2])
results2 = search_engine.search(question2_embedding, top_k=3)

print(f"\n📊 Top {len(results2)} Results:\n")
for i, result in enumerate(results2, 1):
    print(f"  {i}. Page {result['page']} | Similarity: {result['score']:.4f}")
    print(f"     \"{result['text']}\"")
    print()

# Test: Exact keyword match
print("\n🔍 Exact Match Test:")
question3 = "mosquitoes"
print(f"  Question: \"{question3}\"")

question3_embedding = generate_embeddings([question3])
results3 = search_engine.search(question3_embedding, top_k=3)

print(f"\n📊 Top {len(results3)} Results:\n")
for i, result in enumerate(results3, 1):
    print(f"  {i}. Page {result['page']} | Similarity: {result['score']:.4f}")
    print(f"     \"{result['text']}\"")
    print()

print("="*60)
print("✨ All FAISS tests completed successfully!")
print("="*60)
print("\n💡 Key Insights:")
print("  - FAISS provides instant similarity search")
print("  - Works perfectly with sentence-transformers embeddings")
print("  - Can scale to millions of documents")
print("  - IndexFlatIP uses inner product (cosine similarity)")
