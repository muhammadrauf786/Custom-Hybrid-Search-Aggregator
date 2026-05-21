import unittest
from src.aggregator import HybridSearchAggregator, SearchResult

class TestHybridSearchAggregator(unittest.TestCase):
    def setUp(self):
        self.aggregator = HybridSearchAggregator()

    def test_normalization(self):
        results = [
            SearchResult("d1", "A", 10.0),
            SearchResult("d2", "B", 20.0),
            SearchResult("d3", "C", 30.0)
        ]
        norm = self.aggregator._normalize(results)
        self.assertEqual(norm[0].score, 0.0)
        self.assertEqual(norm[1].score, 0.5)
        self.assertEqual(norm[2].score, 1.0)

    def test_normalization_same_score(self):
        results = [
            SearchResult("d1", "A", 10.0),
            SearchResult("d2", "B", 10.0)
        ]
        norm = self.aggregator._normalize(results)
        self.assertEqual(norm[0].score, 1.0)
        self.assertEqual(norm[1].score, 1.0)

    def test_aggregate(self):
        v_res = [SearchResult("d1", "A", 0.9), SearchResult("d2", "B", 0.8)]
        k_res = [SearchResult("d2", "B", 50), SearchResult("d3", "C", 100)]
        
        sources = {"vector": v_res, "keyword": k_res}
        weights = {"vector": 0.8, "keyword": 0.2}
        
        results = self.aggregator.aggregate(sources, weights, top_k=3)
        
        # d1 vector score norm = 1.0 * 0.8 = 0.8 (d1 not in keyword)
        # d2 vector score norm = 0.0 * 0.8 = 0.0, keyword norm = 0.0 * 0.2 = 0.0 -> total 0.0
        # d3 keyword score norm = 1.0 * 0.2 = 0.2 (d3 not in vector)
        
        self.assertEqual(len(results), 3)
        self.assertEqual(results[0].doc_id, "d1")
        self.assertEqual(results[1].doc_id, "d3")
        self.assertEqual(results[2].doc_id, "d2")

if __name__ == "__main__":
    unittest.main()
