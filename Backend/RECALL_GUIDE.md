# Recall@K Evaluation Guide

## 🎯 What is Recall@K?

**Recall@K** measures whether the correct passage appears in the top-K search results.

### Simple Explanation:
- **Recall@1**: Did the correct passage appear **first**?
- **Recall@3**: Did the correct passage appear in the **top 3** results?
- **Recall@5**: Did the correct passage appear in the **top 5** results?

**Higher is better!** A score of 1.0 (100%) means all queries found the right answer.

---

## 🚀 Quick Start

### Run the Test:
```bash
cd Backend
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Mac/Linux

python test_recall.py
```

### Expected Output:
```
============================================================
📊 Retrieval Quality: Recall@K
============================================================
Test queries: 7
Index size: 6 chunks
------------------------------------------------------------

📈 Results:
  Recall@ 1: 71.4% ████████████████████████████████████
  Recall@ 3: 85.7% ██████████████████████████████████████████
  Recall@ 5:100.0% ██████████████████████████████████████████████████

============================================================
💡 Interpretation:
  • Recall@1  = 71% of queries found answer in #1 result
  • Recall@3  = 86% of queries found answer in top 3
  • Recall@5  = 100% of queries found answer in top 5
============================================================
```

---

## 📝 Usage in Your Code

### Basic Usage:
```python
from ml.evaluate_retrieval import recall_at_k
from ml.embeddings import generate_embeddings
from ml.vector_store import DocumentSearch

# After building your search index...
search_engine = DocumentSearch()
search_engine.build_index(chunks, embeddings)

# Create test queries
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

# Calculate Recall@3
score = recall_at_k(search_engine, evaluation_data, k=3)
print(f"Recall@3: {score:.1%}")  # e.g., "Recall@3: 85.0%"
```

### Multiple K Values:
```python
from ml.evaluate_retrieval import evaluate_at_multiple_k

results = evaluate_at_multiple_k(
    search_engine,
    evaluation_data,
    k_values=[1, 3, 5, 10]
)

for k, score in results.items():
    print(f"Recall@{k}: {score:.1%}")
```

### Pretty Printing:
```python
from ml.evaluate_retrieval import print_recall_results

print_recall_results(
    search_engine,
    evaluation_data,
    k_values=[1, 3, 5]
)
```

---

## 📊 Creating Test Data

### Format:
```python
evaluation_data = [
    {
        "question": "Your test question",
        "relevant_text": "Key phrase that should appear in results"
    },
    # Add more test cases...
]
```

### Tips for Good Test Data:

1. **Use actual user questions** if available
2. **Cover different topics** in your document
3. **Include easy and hard queries**
4. **Keep relevant_text specific** but not too long
5. **Aim for 20-50 test cases** for robust evaluation

### Example:
```python
evaluation_data = [
    # Easy query (specific keyword)
    {
        "question": "What is photosynthesis?",
        "relevant_text": "plants convert sunlight"
    },
    
    # Medium query (conceptual)
    {
        "question": "How do plants make food?",
        "relevant_text": "photosynthesis"
    },
    
    # Hard query (requires inference)
    {
        "question": "Why are leaves green?",
        "relevant_text": "chlorophyll"
    }
]
```

---

## 📈 Interpreting Results

### Excellent Performance:
- **Recall@1 > 70%**: Most answers appear first
- **Recall@3 > 85%**: Almost all answers in top 3
- **Recall@5 > 95%**: Nearly perfect retrieval

### Good Performance:
- **Recall@1 > 50%**: Half of answers appear first
- **Recall@3 > 70%**: Most answers in top 3
- **Recall@5 > 85%**: Good overall coverage

### Needs Improvement:
- **Recall@1 < 40%**: Too many wrong first results
- **Recall@3 < 60%**: Answers appearing too low
- **Recall@5 < 70%**: Many queries miss relevant text

---

## 🔧 Improving Recall@K

### If your scores are low:

1. **Adjust Chunk Size**
   ```python
   chunks = chunk_text(text, chunk_size=600, overlap=150)
   ```
   - Larger chunks: more context, may dilute relevance
   - Smaller chunks: more precise, may miss context

2. **Increase Overlap**
   ```python
   chunks = chunk_text(text, chunk_size=500, overlap=150)
   ```
   - More overlap ensures important info isn't split

3. **Use Better Embeddings**
   ```python
   # In ml/embeddings.py, change model:
   model = SentenceTransformer('all-mpnet-base-v2')  # Better but slower
   ```

4. **Add More Context to Queries**
   - Rephrase questions to be more specific
   - Add context words to queries

5. **Increase K Value**
   - If Recall@3 is low but Recall@10 is high, consider returning more results

---

## 🎓 Examples

### Example 1: Medical Document
```python
evaluation_data = [
    {
        "question": "What are the side effects of aspirin?",
        "relevant_text": "stomach bleeding"
    },
    {
        "question": "What is the recommended dose?",
        "relevant_text": "325 mg daily"
    }
]

score = recall_at_k(search_engine, evaluation_data, k=3)
print(f"Medical document Recall@3: {score:.1%}")
```

### Example 2: Research Paper
```python
evaluation_data = [
    {
        "question": "What was the main finding?",
        "relevant_text": "significant improvement"
    },
    {
        "question": "What was the sample size?",
        "relevant_text": "participants"
    }
]

results = evaluate_at_multiple_k(search_engine, evaluation_data)
```

---

## 📚 Integration with Full Evaluation

The `evaluate_retrieval.py` module works standalone, but you can also use it with the full evaluation system:

```python
from ml.evaluation import SearchEvaluator
from ml.evaluate_retrieval import recall_at_k

# Full metrics (Recall, Precision, MRR)
evaluator = SearchEvaluator(search_engine)
full_results = evaluator.evaluate_all(evaluation_data)

# Just Recall@K
recall_score = recall_at_k(search_engine, evaluation_data, k=3)
```

---

## 🔍 Debugging Low Scores

### Check What's Being Retrieved:
```python
example = evaluation_data[0]
question_embedding = generate_embeddings([example["question"]])[0]
results = search_engine.search(question_embedding, top_k=5)

print(f"Question: {example['question']}")
print(f"Looking for: {example['relevant_text']}")
print("\nTop 5 results:")
for i, result in enumerate(results, 1):
    is_relevant = example["relevant_text"] in result["text"]
    print(f"{i}. [{'✓' if is_relevant else '✗'}] {result['text'][:100]}...")
```

This shows you exactly what the search engine is returning and helps identify why relevant text isn't appearing higher.

---

## 📊 Tracking Progress

Keep a log of your Recall@K scores as you make improvements:

```python
import json
from datetime import datetime

results = {
    "date": datetime.now().isoformat(),
    "recall@1": recall_at_k(search_engine, eval_data, k=1),
    "recall@3": recall_at_k(search_engine, eval_data, k=3),
    "recall@5": recall_at_k(search_engine, eval_data, k=5),
    "chunk_size": 500,
    "overlap": 100,
    "model": "all-MiniLM-L6-v2"
}

with open("recall_history.json", "a") as f:
    f.write(json.dumps(results) + "\n")
```

---

## 🎯 Summary

- **Recall@K** = Does the right answer appear in top-K results?
- **Higher K** = More forgiving, easier to get high scores
- **Lower K** = More strict, tests if answer appears first
- **Use Recall@3** as your primary metric (good balance)
- **Track over time** to measure improvements

---

**Questions?** Check the full evaluation docs: `EVALUATION_README.md`
