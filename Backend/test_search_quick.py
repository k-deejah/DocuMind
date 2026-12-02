"""
Quick Search Quality Test - Fast version for testing
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

print("Loading modules...")
from ml.embeddings import generate_embeddings
from ml.vector_store import DocumentSearch
from ml.evaluation import SearchEvaluator

print("✓ Modules loaded\n")

# Simple test data
chunks = [
    {"text": "Malaria is caused by Plasmodium parasites transmitted by mosquito bites.", "page": 1, "chunk_id": 0},
    {"text": "Symptoms include fever, chills, and headache.", "page": 1, "chunk_id": 1},
    {"text": "Prevention: use mosquito nets and insect repellent.", "page": 2, "chunk_id": 2},
    {"text": "Anopheles mosquitoes transmit the disease.", "page": 2, "chunk_id": 3},
    {"text": "Diagnosis through blood tests.", "page": 3, "chunk_id": 4}
]

# Test questions
evaluation_data = [
    {"question": "What causes malaria?", "relevant_text": "Plasmodium"},
    {"question": "How is malaria transmitted?", "relevant_text": "mosquito"},
    {"question": "What are symptoms?", "relevant_text": "fever"},
]

print("🧠 Generating embeddings...")
chunk_texts = [c["text"] for c in chunks]
embeddings = generate_embeddings(chunk_texts)
print(f"✓ Generated {len(embeddings)} embeddings\n")

print("🔍 Building search index...")
search_engine = DocumentSearch()
search_engine.build_index(chunks, embeddings)

print("\n📊 Running evaluation...")
evaluator = SearchEvaluator(search_engine)
results = evaluator.print_results(evaluation_data, k_values=[1, 3, 5])

print("\n✅ Test complete!")
