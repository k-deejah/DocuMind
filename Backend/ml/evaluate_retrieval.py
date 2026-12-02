"""
Retrieval Evaluation: Recall@K Metric
Measures if the correct passage appears in the top-K search results
"""
from typing import List, Dict, Any
from .embeddings import generate_embeddings


def recall_at_k(search_engine, evaluation_data: List[Dict[str, Any]], k: int = 3) -> float:
    """
    Calculate Recall@K: fraction of queries where the relevant text
    appears in the top-k search results.
    
    Args:
        search_engine: DocumentSearch instance with built index
        evaluation_data: List of dicts with 'question' and 'relevant_text'
        k: Number of top results to consider (default: 3)
        
    Returns:
        Recall@K score between 0.0 and 1.0
        
    Example:
        evaluation_data = [
            {
                "question": "What causes malaria?",
                "relevant_text": "Plasmodium parasites"
            },
            {
                "question": "How is malaria transmitted?",
                "relevant_text": "mosquito bites"
            }
        ]
        
        score = recall_at_k(search_engine, evaluation_data, k=3)
        print(f"Recall@3: {score:.2%}")  # e.g., "Recall@3: 85.00%"
    """
    correct = 0
    
    for example in evaluation_data:
        # Generate embedding for the question
        question_embedding = generate_embeddings(
            [example["question"]]
        )
        
        # Search for top-k results
        results = search_engine.search(
            question_embedding,
            top_k=k
        )
        
        # Check if relevant text appears in any of the top-k results
        relevant_text = example["relevant_text"]
        retrieved_texts = [
            result["text"] for result in results
        ]
        
        found = any(
            relevant_text in text
            for text in retrieved_texts
        )
        
        if found:
            correct += 1
    
    return correct / len(evaluation_data)


def evaluate_at_multiple_k(
    search_engine,
    evaluation_data: List[Dict[str, Any]],
    k_values: List[int] = [1, 3, 5, 10]
) -> Dict[int, float]:
    """
    Evaluate Recall@K at multiple K values.
    
    Args:
        search_engine: DocumentSearch instance
        evaluation_data: Test queries with relevant answers
        k_values: List of K values to test
        
    Returns:
        Dictionary mapping K to Recall@K score
        
    Example:
        results = evaluate_at_multiple_k(search_engine, test_data)
        # {1: 0.6, 3: 0.8, 5: 0.95, 10: 1.0}
    """
    results = {}
    
    for k in k_values:
        results[k] = recall_at_k(search_engine, evaluation_data, k)
    
    return results


def print_recall_results(
    search_engine,
    evaluation_data: List[Dict[str, Any]],
    k_values: List[int] = [1, 3, 5, 10]
):
    """
    Print formatted Recall@K results.
    
    Args:
        search_engine: DocumentSearch instance
        evaluation_data: Test queries
        k_values: K values to evaluate
    """
    print("\n" + "="*60)
    print("📊 Retrieval Quality: Recall@K")
    print("="*60)
    print(f"Test queries: {len(evaluation_data)}")
    print(f"Index size: {len(search_engine.chunks)} chunks")
    print("-"*60)
    
    results = evaluate_at_multiple_k(search_engine, evaluation_data, k_values)
    
    print("\n📈 Results:")
    for k in k_values:
        score = results[k]
        bar = "█" * int(score * 50)
        print(f"  Recall@{k:2d}: {score:5.1%} {bar}")
    
    print("\n" + "="*60)
    print("💡 Interpretation:")
    print(f"  • Recall@1  = {results[1]:.0%} of queries found answer in #1 result")
    print(f"  • Recall@3  = {results[3]:.0%} of queries found answer in top 3")
    print(f"  • Recall@5  = {results[5]:.0%} of queries found answer in top 5")
    if 10 in results:
        print(f"  • Recall@10 = {results[10]:.0%} of queries found answer in top 10")
    print("="*60 + "\n")
    
    return results


if __name__ == "__main__":
    """
    Quick test of the recall_at_k function
    """
    print("Testing recall_at_k function...")
    print("Run test_search_quick.py for full evaluation")
