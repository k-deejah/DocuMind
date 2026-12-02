"""
Simple test script for Recall@K evaluation
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from ml.embeddings import generate_embeddings
from ml.vector_store import DocumentSearch
from ml.evaluate_retrieval import recall_at_k, print_recall_results

print("="*60)
print("🧪 Testing Recall@K Evaluation")
print("="*60)

# Step 1: Create test document chunks
print("\n📄 Creating test document chunks...")
chunks = [
    {
        "text": "Malaria is a life-threatening disease caused by Plasmodium parasites that are transmitted to people through the bites of infected female Anopheles mosquitoes.",
        "page": 1,
        "chunk_id": 0
    },
    {
        "text": "The symptoms of malaria include fever, chills, headache, nausea, and vomiting. In severe cases, it can cause organ failure and death.",
        "page": 1,
        "chunk_id": 1
    },
    {
        "text": "Prevention methods include using insecticide-treated mosquito nets, indoor residual spraying, and taking antimalarial medications when traveling to endemic areas.",
        "page": 2,
        "chunk_id": 2
    },
    {
        "text": "Anopheles mosquitoes are the primary vectors that transmit malaria parasites from person to person during blood meals.",
        "page": 2,
        "chunk_id": 3
    },
    {
        "text": "Diagnosis is typically made through microscopic examination of blood films or rapid diagnostic tests that detect parasite antigens.",
        "page": 3,
        "chunk_id": 4
    },
    {
        "text": "Treatment involves antimalarial drugs such as artemisinin-based combination therapies (ACTs), which are highly effective against most malaria parasites.",
        "page": 3,
        "chunk_id": 5
    }
]
print(f"✓ Created {len(chunks)} document chunks")

# Step 2: Generate embeddings
print("\n🧠 Generating embeddings...")
chunk_texts = [chunk["text"] for chunk in chunks]
embeddings = generate_embeddings(chunk_texts)
print(f"✓ Generated {len(embeddings)} embeddings")

# Step 3: Build search index
print("\n🔍 Building FAISS search index...")
search_engine = DocumentSearch()
search_engine.build_index(chunks, embeddings)

# Step 4: Create evaluation dataset
print("\n📋 Creating test queries...")
evaluation_data = [
    {
        "question": "What is malaria?",
        "relevant_text": "disease caused by Plasmodium"
    },
    {
        "question": "How do humans get malaria?",
        "relevant_text": "mosquito bites"
    },
    {
        "question": "What are the symptoms of malaria?",
        "relevant_text": "fever"
    },
    {
        "question": "How can malaria be prevented?",
        "relevant_text": "mosquito nets"
    },
    {
        "question": "What mosquitoes transmit malaria?",
        "relevant_text": "Anopheles"
    },
    {
        "question": "How is malaria diagnosed?",
        "relevant_text": "blood"
    },
    {
        "question": "What drugs treat malaria?",
        "relevant_text": "artemisinin"
    }
]
print(f"✓ Created {len(evaluation_data)} test queries")

# Step 5: Calculate Recall@K
print("\n📊 Calculating Recall@K metrics...")
print_recall_results(search_engine, evaluation_data, k_values=[1, 3, 5, 10])

# Step 6: Show individual K values
print("\n🔢 Individual Recall@K scores:")
for k in [1, 3, 5]:
    score = recall_at_k(search_engine, evaluation_data, k=k)
    print(f"  Recall@{k}: {score:.2%}")

# Step 7: Show example search
print("\n" + "="*60)
print("🔎 Example Search (First Query)")
print("="*60)
example = evaluation_data[0]
print(f"\n❓ Question: \"{example['question']}\"")
print(f"🎯 Looking for: \"{example['relevant_text']}\"")
print("-"*60)

question_embedding = generate_embeddings([example["question"]])[0]
results = search_engine.search(question_embedding, top_k=3)

for i, result in enumerate(results, 1):
    is_relevant = example["relevant_text"].lower() in result["text"].lower()
    marker = "✓ FOUND!" if is_relevant else "✗ Not relevant"
    
    print(f"\n#{i} - Score: {result['score']:.3f} {marker}")
    print(f"Page {result['page']}")
    print(f"Text: {result['text'][:150]}...")

print("\n" + "="*60)
print("✅ Recall@K evaluation complete!")
print("="*60)
