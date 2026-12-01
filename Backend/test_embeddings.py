"""
Test script for embeddings functionality
Run with: python test_embeddings.py
"""
from ml.embeddings import generate_embeddings, compute_similarity, find_similar_documents

def main():
    print("🧪 Testing DocuMind Embeddings\n")
    
    # Sample documents
    documents = [
        "Machine learning is a subset of artificial intelligence.",
        "Python is a popular programming language for data science.",
        "Neural networks are inspired by the human brain.",
        "FastAPI is a modern web framework for building APIs.",
        "Natural language processing helps computers understand text."
    ]
    
    # Sample query
    query = "What is AI and machine learning?"
    
    print("📄 Sample Documents:")
    for i, doc in enumerate(documents, 1):
        print(f"  {i}. {doc}")
    
    print(f"\n🔍 Query: {query}\n")
    
    # Generate embeddings
    print("⚙️  Generating embeddings...")
    doc_embeddings = generate_embeddings(documents)
    query_embedding = generate_embeddings([query])[0]
    
    print(f"✅ Document embeddings shape: {doc_embeddings.shape}")
    print(f"✅ Query embedding shape: {query_embedding.shape}\n")
    
    # Find similar documents
    print("🎯 Finding most similar documents...")
    top_indices = find_similar_documents(query_embedding, doc_embeddings, top_k=3)
    
    print("\n📊 Top 3 Most Similar Documents:\n")
    for rank, idx in enumerate(top_indices, 1):
        similarity = compute_similarity(query_embedding, doc_embeddings[idx])
        print(f"  {rank}. Document {idx + 1} (Similarity: {similarity:.4f})")
        print(f"     \"{documents[idx]}\"\n")
    
    print("✨ Test completed successfully!")

if __name__ == "__main__":
    main()
