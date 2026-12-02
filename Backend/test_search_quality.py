"""
Test Script: Measure DocuMind PDF Search Accuracy
Tests the semantic search quality using real evaluation data
"""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from ml.pdf_processor import extract_text_from_pdf
from ml.text_chunker import chunk_text
from ml.embeddings import generate_embeddings
from ml.vector_store import DocumentSearch
from ml.evaluation import SearchEvaluator


def create_test_evaluation_data():
    """
    Create test queries with known relevant answers.
    In production, you'd have human-annotated test data.
    """
    return [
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
            "question": "How is malaria prevented?",
            "relevant_text": "mosquito nets"
        },
        {
            "question": "What causes malaria transmission?",
            "relevant_text": "Anopheles mosquitoes"
        }
    ]


def test_search_quality_with_pdf(pdf_path: str):
    """
    Test search quality on a real PDF document.
    
    Args:
        pdf_path: Path to PDF file to test
    """
    print("\n" + "="*60)
    print("🧪 Testing DocuMind Search Quality")
    print("="*60)
    
    # Step 1: Process PDF
    print(f"\n📄 Processing PDF: {pdf_path}")
    text = extract_text_from_pdf(pdf_path)
    
    if not text or not text.strip():
        print("❌ Error: Could not extract text from PDF")
        return
    
    print(f"✓ Extracted {len(text)} characters")
    
    # Step 2: Chunk text
    print("\n✂️  Chunking text...")
    chunks = chunk_text(
        text,
        chunk_size=500,
        overlap=100,
        metadata={"source": pdf_path}
    )
    print(f"✓ Created {len(chunks)} chunks")
    
    # Step 3: Generate embeddings
    print("\n🧠 Generating embeddings...")
    chunk_texts = [chunk["text"] for chunk in chunks]
    embeddings = generate_embeddings(chunk_texts)
    print(f"✓ Generated {len(embeddings)} embeddings")
    
    # Step 4: Build search index
    print("\n🔍 Building search index...")
    search_engine = DocumentSearch()
    search_engine.build_index(chunks, embeddings)
    
    # Step 5: Run evaluation
    print("\n📊 Running evaluation tests...")
    evaluator = SearchEvaluator(search_engine)
    evaluation_data = create_test_evaluation_data()
    
    # Print detailed results
    results = evaluator.print_results(
        evaluation_data,
        k_values=[1, 3, 5, 10]
    )
    
    # Step 6: Show example searches
    print("\n" + "="*60)
    print("🔎 Example Search Results")
    print("="*60)
    
    for i, example in enumerate(evaluation_data[:3], 1):
        print(f"\n📝 Query {i}: \"{example['question']}\"")
        print(f"   Looking for: \"{example['relevant_text']}\"")
        print("-"*60)
        
        question_embedding = generate_embeddings([example["question"]])[0]
        results = search_engine.search(question_embedding, top_k=3)
        
        for rank, result in enumerate(results, 1):
            # Highlight if relevant text is found
            is_relevant = example["relevant_text"].lower() in result["text"].lower()
            marker = "✓ RELEVANT" if is_relevant else ""
            
            print(f"\n   Rank {rank} (score: {result['score']:.3f}) {marker}")
            print(f"   Page {result['page']}")
            print(f"   Text: {result['text'][:200]}...")
    
    return results


def test_search_quality_simple():
    """
    Test search quality with simulated document chunks.
    Use when you don't have a PDF file.
    """
    print("\n" + "="*60)
    print("🧪 Testing DocuMind Search Quality (Simulated Data)")
    print("="*60)
    
    # Create simulated document chunks
    chunks = [
        {
            "text": "Malaria is a disease caused by Plasmodium parasites transmitted through mosquito bites.",
            "page": 1,
            "chunk_id": 0
        },
        {
            "text": "Symptoms include fever, chills, and headache. Severe cases can be fatal.",
            "page": 1,
            "chunk_id": 1
        },
        {
            "text": "Prevention methods include mosquito nets, insect repellent, and antimalarial drugs.",
            "page": 2,
            "chunk_id": 2
        },
        {
            "text": "Anopheles mosquitoes are the primary vectors for malaria transmission.",
            "page": 2,
            "chunk_id": 3
        },
        {
            "text": "Diagnosis is confirmed through blood tests that detect parasites.",
            "page": 3,
            "chunk_id": 4
        }
    ]
    
    print(f"\n✓ Created {len(chunks)} simulated chunks")
    
    # Generate embeddings
    print("\n🧠 Generating embeddings...")
    chunk_texts = [chunk["text"] for chunk in chunks]
    embeddings = generate_embeddings(chunk_texts)
    print(f"✓ Generated {len(embeddings)} embeddings")
    
    # Build search index
    print("\n🔍 Building search index...")
    search_engine = DocumentSearch()
    search_engine.build_index(chunks, embeddings)
    
    # Run evaluation
    print("\n📊 Running evaluation tests...")
    evaluator = SearchEvaluator(search_engine)
    evaluation_data = create_test_evaluation_data()
    
    results = evaluator.print_results(
        evaluation_data,
        k_values=[1, 3, 5]
    )
    
    return results


if __name__ == "__main__":
    import os
    
    print("\n🎯 DocuMind Search Quality Test")
    print("Choose test mode:")
    print("1. Test with real PDF (sample.pdf)")
    print("2. Test with simulated data")
    
    # Check if sample PDF exists
    sample_pdf = Path(__file__).parent / "sample.pdf"
    
    if sample_pdf.exists():
        print(f"\n✓ Found sample.pdf")
        choice = input("\nEnter choice (1 or 2, default=1): ").strip() or "1"
    else:
        print(f"\n⚠️  sample.pdf not found")
        choice = "2"
    
    if choice == "1" and sample_pdf.exists():
        test_search_quality_with_pdf(str(sample_pdf))
    else:
        test_search_quality_simple()
    
    print("\n✅ Test complete!")
