from sentence_transformers import SentenceTransformer
import numpy as np

# Load our pretrained embedding model
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

def generate_embeddings(texts):
    """
    Convert a list of text passages into numerical vectors.
    
    Args:
        texts: List of text strings to embed
        
    Returns:
        numpy.ndarray: Array of embeddings with shape (len(texts), embedding_dim)
    """
    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )
    return embeddings


def compute_similarity(embedding1, embedding2):
    """
    Compute cosine similarity between two embeddings.
    
    Args:
        embedding1: First embedding vector
        embedding2: Second embedding vector
        
    Returns:
        float: Similarity score between 0 and 1
    """
    return np.dot(embedding1, embedding2)


def find_similar_documents(query_embedding, document_embeddings, top_k=5):
    """
    Find the most similar documents to a query.
    
    Args:
        query_embedding: Embedding vector for the query
        document_embeddings: Array of document embedding vectors
        top_k: Number of top results to return
        
    Returns:
        list: Indices of the top_k most similar documents
    """
    similarities = np.dot(document_embeddings, query_embedding)
    top_indices = np.argsort(similarities)[::-1][:top_k]
    return top_indices.tolist()
