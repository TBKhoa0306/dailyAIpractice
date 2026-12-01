def get_top_k(results : list[tuple[str, float, int]], k : int = 3, min_score : float = 0.5) -> list[tuple[str, float, int]]:
    """This function filters documents above min_score and returns the top k ranked results."""
    
    # Filtering the docs those score >= min_score
    filtered = [doc for doc in results if doc[1] >= min_score]
    # Ranking the filtered list base on score and length
    ranked = sorted(filtered, key = lambda doc: (-doc[1], doc[2]))
    # Returning the first maximum results 
    return ranked[0 : k]

docs = [
    ("doc_1", 0.85, 250),
    ("doc_2", 0.42, 100),
    ("doc_3", 0.92, 300),
    ("doc_4", 0.85, 120),
    ("doc_5", 0.92, 180),
    ("doc_6", 0.60, 90),
]
print("Default:", get_top_k(docs))
print("Custom:", get_top_k(docs, k=2, min_score=0.8))