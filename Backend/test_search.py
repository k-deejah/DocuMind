"""
Test search functionality with sample data
"""
from ml.embeddings import generate_embeddings
from ml.vector_store import DocumentSearch

print("🧪 Testing Document Search\n")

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
    print(f"  {i}. Page {chunk['page']}: {chunk['text']}")

search_engine = DocumentSearch()

# Convert document chunks into embeddings
print("\n⚙️  Generating embeddings...")
texts = [chunk["text"] for chunk in chunks]
embeddings = generate_embeddings(texts)
print(f"✅ Generated {len(embeddings)} embeddings")

# Build the search index
print("\n🔧 Building search index...")
search_engine.build_index(chunks, embeddings)

# Search using a question
print("\n🔍 Searching...")
question = "How do humans get malaria?"
print(f"Question: \"{question}\"\n")

question_embedding = generate_embeddings([question])
results = search_engine.search(question_embedding)

print("📊 Search Results:\n")
for i, result in enumerate(results, 1):
    print(f"Result {i}:")
    print(f"  Page: {result['page']}")
    print(f"  Similarity: {round(result['score'], 4)}")
    print(f"  Text: {result['text']}")
    print()

# Example response format (as shown in the prompt)
print("\n📋 API Response Format:")
example_response = {
    "message": "Document processed successfully",
    "filename": "sample.pdf",
    "pages": 5,
    "chunks": 12
}
print(example_response)

print("\n✨ Test completed successfully!")
