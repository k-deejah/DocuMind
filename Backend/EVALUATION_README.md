# DocuMind Search Quality Evaluation

This module evaluates how well DocuMind's semantic search retrieves relevant information from documents.

## 📊 Metrics Included

### 1. **Recall@K**
- **What it measures**: Does the relevant text appear in the top-K results?
- **Range**: 0.0 to 1.0 (higher is better)
- **Example**: Recall@3 = 0.80 means 80% of queries found relevant text in top 3 results

### 2. **Precision@K**
- **What it measures**: What percentage of top-K results are relevant?
- **Range**: 0.0 to 1.0 (higher is better)
- **Example**: Precision@3 = 0.67 means on average, 2 out of 3 top results are relevant

### 3. **MRR (Mean Reciprocal Rank)**
- **What it measures**: How high does the first relevant result appear?
- **Range**: 0.0 to 1.0 (higher is better)
- **Example**: MRR = 0.75 means relevant results typically appear in position 1-2

## 🚀 Quick Start

### Run Quick Test (Simulated Data)
```bash
cd Backend
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Mac/Linux

python test_search_quick.py
```

### Run Full Test (Real PDF)
```bash
python test_search_quality.py
```

## 📝 Example Output

```
============================================================
📊 DocuMind Search Quality Evaluation
============================================================
Test queries: 5
Index size: 10 chunks
------------------------------------------------------------

📈 Recall@K (higher is better)
   Measures: Does relevant text appear in top-k?
   Recall@ 1: 60.00%
   Recall@ 3: 80.00%
   Recall@ 5: 100.00%

🎯 Precision@K (higher is better)
   Measures: What % of top-k results are relevant?
   Precision@ 1: 60.00%
   Precision@ 3: 46.67%
   Precision@ 5: 32.00%

⚡ Mean Reciprocal Rank (higher is better)
   Measures: How high is the first relevant result?
   MRR: 0.733

============================================================
```

## 🔧 Using in Your Code

### Basic Usage
```python
from ml.evaluation import SearchEvaluator
from ml.vector_store import DocumentSearch

# After building your search index
search_engine = DocumentSearch()
search_engine.build_index(chunks, embeddings)

# Create evaluator
evaluator = SearchEvaluator(search_engine)

# Define test cases
evaluation_data = [
    {
        "question": "What is malaria?",
        "relevant_text": "disease caused by Plasmodium"
    },
    {
        "question": "How is it transmitted?",
        "relevant_text": "mosquito bites"
    }
]

# Run evaluation
results = evaluator.evaluate_all(evaluation_data, k_values=[1, 3, 5])
print(results)
```

### Print Formatted Results
```python
evaluator.print_results(evaluation_data, k_values=[1, 3, 5, 10])
```

### Individual Metrics
```python
# Recall@3
recall = evaluator.recall_at_k(evaluation_data, k=3)

# Precision@5
precision = evaluator.precision_at_k(evaluation_data, k=5)

# MRR
mrr = evaluator.mean_reciprocal_rank(evaluation_data, max_k=10)
```

## 📋 Creating Test Data

For production use, create human-annotated evaluation data:

```python
evaluation_data = [
    {
        "question": "Your test question here",
        "relevant_text": "Key phrase that should appear in results"
    },
    # Add 20-50 test cases for robust evaluation
]
```

**Tips for good test data:**
1. Cover different query types (factual, analytical, comparative)
2. Include easy and hard queries
3. Use actual user questions if available
4. Test edge cases (ambiguous queries, typos)

## 🎯 Interpreting Results

### Good Performance
- **Recall@3 > 70%**: Most queries find relevant results in top 3
- **MRR > 0.6**: Relevant results usually in position 1-2
- **Precision@3 > 50%**: Half of top results are relevant

### Needs Improvement
- **Recall@3 < 50%**: Many queries miss relevant results
- **MRR < 0.3**: Relevant results appear low in rankings
- **Precision@3 < 30%**: Too many irrelevant results

## 🔄 Improving Search Quality

If metrics are low:
1. **Adjust chunking**: Try different chunk sizes (300-700 tokens)
2. **Add overlap**: Use 50-150 token overlap between chunks
3. **Better embeddings**: Use larger models (all-mpnet-base-v2)
4. **Hybrid search**: Combine semantic + keyword search
5. **Query expansion**: Rephrase queries before searching

## 📚 References

- Recall@K: Standard IR metric for retrieval coverage
- Precision@K: Standard IR metric for result quality
- MRR: Used in search engine evaluation (e.g., TREC competitions)
