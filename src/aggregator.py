from typing import List, Dict, Any

class SearchResult:
    def __init__(self, doc_id: str, content: str, score: float):
        self.doc_id = doc_id
        self.content = content
        self.score = score

class HybridSearchAggregator:
    def _normalize(self, results: List[SearchResult]) -> List[SearchResult]:
        if not results:
            return []
        
        scores = [r.score for r in results]
        min_score = min(scores)
        max_score = max(scores)
        
        normalized = []
        for r in results:
            if max_score == min_score:
                norm_score = 1.0 # If all scores are the same, they all get 1.0
            else:
                norm_score = (r.score - min_score) / (max_score - min_score)
            
            normalized.append(SearchResult(r.doc_id, r.content, norm_score))
            
        return normalized

    def aggregate(self, source_results: Dict[str, List[SearchResult]], weights: Dict[str, float], top_k: int = 5) -> List[SearchResult]:
        """
        Aggregates, normalizes, and ranks results from multiple sources.
        """
        combined_scores: Dict[str, float] = {}
        content_map: Dict[str, str] = {}
        
        for source, results in source_results.items():
            weight = weights.get(source, 1.0)
            norm_results = self._normalize(results)
            
            for r in norm_results:
                if r.doc_id not in combined_scores:
                    combined_scores[r.doc_id] = 0.0
                    content_map[r.doc_id] = r.content
                
                # Add weighted normalized score
                combined_scores[r.doc_id] += (r.score * weight)
                
        # Sort by score descending
        sorted_ids = sorted(combined_scores.keys(), key=lambda x: combined_scores[x], reverse=True)
        
        final_results = []
        for doc_id in sorted_ids[:top_k]:
            final_results.append(SearchResult(doc_id, content_map[doc_id], combined_scores[doc_id]))
            
        return final_results

if __name__ == "__main__":
    vector_results = [
        SearchResult("doc1", "Semantic match A", 0.95),
        SearchResult("doc2", "Semantic match B", 0.80)
    ]
    keyword_results = [
        SearchResult("doc2", "Semantic match B", 12.5),
        SearchResult("doc3", "Keyword match C", 15.0)
    ]
    
    aggregator = HybridSearchAggregator()
    
    source_res = {
        "vector": vector_results,
        "keyword": keyword_results
    }
    
    weights = {
        "vector": 0.7,
        "keyword": 0.3
    }
    
    results = aggregator.aggregate(source_res, weights, top_k=2)
    
    print("Top Hybrid Results:")
    for r in results:
        print(f"Doc: {r.doc_id}, Score: {r.score:.3f}, Content: {r.content}")
