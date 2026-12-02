"""
Complete Retrieval Evaluation Script
Tests DocuMind search engine with controlled corpus and known relevant passages
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from ml.embeddings import generate_embeddings
from ml.vector_store import DocumentSearch
from ml.evaluation_data import passages, evaluation_questions


def evaluate_retrieval(search_engine, questions, k_values=(1, 3, 5)):
    """
    Comprehensive retrieval evaluation with Recall@K and MRR.
    
    Args:
        search_engine: DocumentSearch instance with built index
        questions: List of dicts with 'question' and 'relevant_ids'
        k_values: Tuple of K values to evaluate (default: 1, 3, 5)
        
    Returns:
        Tuple of (results_summary, mrr)
    """
    results_summary = {
        k: [] for k in k_values
    }
    reciprocal_ranks = []
    max_k = max(k_values)
    
    for example in questions:
        question = example["question"]
        relevant_ids = set(example["relevant_ids"])
        
        # Embed the question
        query_embedding = generate_embeddings([question])
        
        # Retrieve the top results
        results = search_engine.search(
            query_embedding,
            top_k=max_k
        )
        
        retrieved_ids = [
            result["chunk_id"] for result in results
        ]
        
        # Calculate Recall@K
        for k in k_values:
            retrieved_at_k = set(retrieved_ids[:k])
            relevant_found = len(
                relevant_ids.intersection(retrieved_at_k)
            )
            recall = relevant_found / len(relevant_ids)
            results_summary[k].append(recall)
        
        # Calculate reciprocal rank
        reciprocal_rank = 0
        for rank, chunk_id in enumerate(retrieved_ids, start=1):
            if chunk_id in relevant_ids:
                reciprocal_rank = 1 / rank
                break
        reciprocal_ranks.append(reciprocal_rank)
    
    print("\n========== RETRIEVAL EVALUATION ==========")
    for k, scores in results_summary.items():
        average_recall = sum(scores) / len(scores)
        print(f"Recall@{k}: {average_recall:.4f}")
    
    mrr = sum(reciprocal_ranks) / len(reciprocal_ranks)
    print(f"MRR: {mrr:.4f}")
    print("==========================================")
    
    return results_summary, mrr


def print_detailed_results(search_engine, questions, k=5):
    """
    Print detailed search results for each question.
    """
    print("\n" + "="*70)
    print("DETAILED SEARCH RESULTS")
    print("="*70)
    
    for i, example in enumerate(questions, 1):
        question = example["question"]
        relevant_ids = set(example["relevant_ids"])
        
        print(f"\n📝 Query {i}: \"{question}\"")
        print(f"   Expected: {', '.join(relevant_ids)}")
        print("-"*70)
        
        # Search
        query_embedding = generate_embeddings([question])
        results = search_engine.search(query_embedding, top_k=k)
        
        # Show results
        for rank, result in enumerate(results, 1):
            chunk_id = result["chunk_id"]
            is_relevant = chunk_id in relevant_ids
            marker = "✓ RELEVANT" if is_relevant else "✗"
            
            print(f"\n   #{rank} - {chunk_id} (score: {result['score']:.4f}) {marker}")
            print(f"   Page {result['page']}")
            print(f"   Text: {result['text']}")
        
        print()
    
    print("="*70)


def run_full_evaluation():
    """
    Run complete evaluation with the controlled corpus.
    """
    print("="*70)
    print("🧪 DocuMind Retrieval Evaluation")
    print("="*70)
    
    # Step 1: Build the search index
    print("\n📚 Building search index...")
    print(f"   Corpus size: {len(passages)} passages")
    print(f"   Test queries: {len(evaluation_questions)} questions")
    
    search_engine = DocumentSearch()
    passage_texts = [passage["text"] for passage in passages]
    
    print("\n🧠 Generating embeddings...")
    passage_embeddings = generate_embeddings(passage_texts)
    
    print("🔍 Building FAISS index...")
    search_engine.build_index(passages, passage_embeddings)
    
    # Step 2: Run evaluation
    print("\n📊 Running evaluation...")
    results_summary, mrr = evaluate_retrieval(
        search_engine,
        evaluation_questions,
        k_values=(1, 3, 5)
    )
    
    # Step 3: Show detailed results
    print_detailed_results(search_engine, evaluation_questions, k=5)
    
    # Step 4: Interpretation
    print("\n" + "="*70)
    print("💡 INTERPRETATION")
    print("="*70)
    
    for k, scores in results_summary.items():
        avg = sum(scores) / len(scores)
        print(f"\nRecall@{k}: {avg:.1%}")
        
        if avg >= 0.9:
            print(f"  ✅ Excellent! Almost all relevant passages found in top {k}")
        elif avg >= 0.7:
            print(f"  ✓ Good! Most relevant passages found in top {k}")
        elif avg >= 0.5:
            print(f"  ⚠️  Fair. Many relevant passages missing from top {k}")
        else:
            print(f"  ❌ Poor. Most relevant passages not in top {k}")
    
    print(f"\nMRR: {mrr:.3f}")
    if mrr >= 0.8:
        print("  ✅ Excellent! Relevant passages typically rank first")
    elif mrr >= 0.6:
        print("  ✓ Good! Relevant passages usually in top positions")
    elif mrr >= 0.4:
        print("  ⚠️  Fair. Relevant passages appear mid-rankings")
    else:
        print("  ❌ Poor. Relevant passages rank too low")
    
    print("\n" + "="*70)
    print("✅ Evaluation Complete!")
    print("="*70 + "\n")
    
    return results_summary, mrr


if __name__ == "__main__":
    run_full_evaluation()
