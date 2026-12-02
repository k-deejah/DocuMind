"""
Search Quality Evaluation Module for DocuMind
Measures how well the semantic search retrieves relevant information
"""
import numpy as np
from typing import List, Dict, Any
from .embeddings import generate_embeddings
from .vector_store import DocumentSearch


class SearchEvaluator:
    """
    Evaluates search engine quality using standard IR metrics:
    - Recall@K: How many relevant docs are in top-k results
    - Precision@K: What fraction of top-k results are relevant
    - MRR (Mean Reciprocal Rank): Average position of first relevant result
    """
    
    def __init__(self, search_engine: DocumentSearch):
        self.search_engine = search_engine
    
    def recall_at_k(
        self,
        evaluation_data: List[Dict[str, Any]],
        k: int = 3
    ) -> float:
        """
        Calculate Recall@K: fraction of queries where relevant text
        appears in top-k results.
        
        Args:
            evaluation_data: List of dicts with 'question' and 'relevant_text'
            k: Number of top results to consider
            
        Returns:
            Recall@K score (0.0 to 1.0)
            
        Example:
            evaluation_data = [
                {
                    "question": "What causes malaria?",
                    "relevant_text": "Plasmodium parasites"
                },
                {
                    "question": "How is it transmitted?",
                    "relevant_text": "mosquito bites"
                }
            ]
        """
        if not evaluation_data:
            return 0.0
        
        correct = 0
        
        for example in evaluation_data:
            # Generate embedding for the question
            question_embedding = generate_embeddings(
                [example["question"]]
            )[0]
            
            # Search for top-k results
            results = self.search_engine.search(
                question_embedding,
                top_k=k
            )
            
            relevant_text = example["relevant_text"].lower()
            retrieved_texts = [
                result["text"].lower() for result in results
            ]
            
            # Check if relevant text is found in any of the top-k results
            found = any(
                relevant_text in text
                for text in retrieved_texts
            )
            
            if found:
                correct += 1
        
        return correct / len(evaluation_data)
    
    def precision_at_k(
        self,
        evaluation_data: List[Dict[str, Any]],
        k: int = 3
    ) -> float:
        """
        Calculate Precision@K: average fraction of top-k results
        that are relevant.
        
        Args:
            evaluation_data: List with 'question' and 'relevant_text'
            k: Number of top results to consider
            
        Returns:
            Average Precision@K (0.0 to 1.0)
        """
        if not evaluation_data:
            return 0.0
        
        total_precision = 0.0
        
        for example in evaluation_data:
            question_embedding = generate_embeddings(
                [example["question"]]
            )[0]
            
            results = self.search_engine.search(
                question_embedding,
                top_k=k
            )
            
            relevant_text = example["relevant_text"].lower()
            
            # Count how many of the top-k results are relevant
            relevant_count = sum(
                1 for result in results
                if relevant_text in result["text"].lower()
            )
            
            precision = relevant_count / len(results) if results else 0.0
            total_precision += precision
        
        return total_precision / len(evaluation_data)
    
    def mean_reciprocal_rank(
        self,
        evaluation_data: List[Dict[str, Any]],
        max_k: int = 10
    ) -> float:
        """
        Calculate MRR: average of 1/rank of first relevant result.
        Higher is better (1.0 = relevant result always first).
        
        Args:
            evaluation_data: List with 'question' and 'relevant_text'
            max_k: Maximum number of results to check
            
        Returns:
            MRR score (0.0 to 1.0)
        """
        if not evaluation_data:
            return 0.0
        
        total_rr = 0.0
        
        for example in evaluation_data:
            question_embedding = generate_embeddings(
                [example["question"]]
            )[0]
            
            results = self.search_engine.search(
                question_embedding,
                top_k=max_k
            )
            
            relevant_text = example["relevant_text"].lower()
            
            # Find rank of first relevant result
            for rank, result in enumerate(results, start=1):
                if relevant_text in result["text"].lower():
                    total_rr += 1.0 / rank
                    break
            # If not found, reciprocal rank is 0
        
        return total_rr / len(evaluation_data)
    
    def evaluate_all(
        self,
        evaluation_data: List[Dict[str, Any]],
        k_values: List[int] = [1, 3, 5, 10]
    ) -> Dict[str, float]:
        """
        Run all evaluation metrics at different k values.
        
        Args:
            evaluation_data: List with 'question' and 'relevant_text'
            k_values: List of k values to evaluate
            
        Returns:
            Dictionary with all metrics
        """
        results = {}
        
        for k in k_values:
            results[f"recall@{k}"] = self.recall_at_k(
                evaluation_data,
                k
            )
            results[f"precision@{k}"] = self.precision_at_k(
                evaluation_data,
                k
            )
        
        results["mrr"] = self.mean_reciprocal_rank(
            evaluation_data,
            max_k=max(k_values)
        )
        
        return results
    
    def print_results(
        self,
        evaluation_data: List[Dict[str, Any]],
        k_values: List[int] = [1, 3, 5]
    ):
        """
        Print formatted evaluation results.
        """
        print("\n" + "="*60)
        print("📊 DocuMind Search Quality Evaluation")
        print("="*60)
        print(f"Test queries: {len(evaluation_data)}")
        print(f"Index size: {len(self.search_engine.chunks)} chunks")
        print("-"*60)
        
        results = self.evaluate_all(evaluation_data, k_values)
        
        print("\n📈 Recall@K (higher is better)")
        print("   Measures: Does relevant text appear in top-k?")
        for k in k_values:
            score = results[f"recall@{k}"]
            print(f"   Recall@{k:2d}: {score:.2%}")
        
        print("\n🎯 Precision@K (higher is better)")
        print("   Measures: What % of top-k results are relevant?")
        for k in k_values:
            score = results[f"precision@{k}"]
            print(f"   Precision@{k:2d}: {score:.2%}")
        
        print("\n⚡ Mean Reciprocal Rank (higher is better)")
        print("   Measures: How high is the first relevant result?")
        print(f"   MRR: {results['mrr']:.3f}")
        
        print("\n" + "="*60)
        
        return results
