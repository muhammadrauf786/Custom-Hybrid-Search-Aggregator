# Custom Hybrid Search Aggregator: Min-Max Score Fusion in Python

A small Python library that merges search results from multiple providers, such as a vector database and a BM25 keyword engine, by min-max normalizing each source score range to 0.0 to 1.0, applying per-source weights, deduplicating by doc_id, and returning one ranked top-k list for RAG and hybrid search pipelines.

Full write-up: https://muhammadrauf.com/hybrid-search-aggregator-python-score-normalization/

## Features

- SearchResult container: doc_id, content, score
- Per-source min-max normalization, identical scores become 1.0 instead of dividing by zero
- Weighted merging, for example 0.7 semantic and 0.3 keyword
- Deduplication: the same doc_id from multiple sources has weighted scores added together
- Empty result lists return an empty ranking safely
- Standard library only, Python 3.9 or newer

## Installation

```bash
git clone https://github.com/muhammadrauf786/Custom-Hybrid-Search-Aggregator.git
cd Custom-Hybrid-Search-Aggregator
python src/aggregator.py
```

## Usage

```python
from src.aggregator import HybridSearchAggregator, SearchResult

vector_results = [
    SearchResult("doc1", "Semantic match A", 0.95),
    SearchResult("doc2", "Semantic match B", 0.80),
]
keyword_results = [
    SearchResult("doc2", "Semantic match B", 12.5),
    SearchResult("doc3", "Keyword match C", 15.0),
]

aggregator = HybridSearchAggregator()
results = aggregator.aggregate(
    {"vector": vector_results, "keyword": keyword_results},
    {"vector": 0.7, "keyword": 0.3},
    top_k=5,
)
for r in results:
    print(r.doc_id, round(r.score, 3), r.content)
```

Demo output, verified:

```text
Top Hybrid Results:
Doc: doc1, Score: 0.700, Content: Semantic match A
Doc: doc3, Score: 0.300, Content: Keyword match C
```

Note that doc2, found by both sources, totals 0.0 because it is the lowest result in each list. See Limitations.

## Configuration

No environment variables. Weights are passed per source in code. Choose them from evaluation data for your corpus, not from the demo values.

## Testing

```bash
python -m unittest discover -s tests -v
```

Three tests cover normalization, identical scores, and aggregate ordering. All three pass.

## Limitations

- Min-max always maps the best result of a source to 1.0 and the worst to 0.0, even when all results are excellent or all are weak
- A single result from a source always normalizes to 1.0, whatever its quality
- A document found by every source can still total 0.0 if it ranks last in each list, so consensus is not protected
- Tightly clustered cosine scores are stretched across the full range, exaggerating small differences
- Weights are not validated: a missing weight defaults to 1.0, negative weights invert a source, weights above 1 produce scores above 1.0
- top_k is not validated: zero returns empty, negative slices from the end
- NaN and infinity scores produce NaN totals silently
- Lower-is-better distance scores are ranked backwards, direction is assumed higher is better
- Content conflicts keep the first source text, ties keep insertion order, neither is a stated policy
- No relevance threshold, no evaluation harness, no real provider integrations: callers fetch candidates themselves
- Compare against reciprocal rank fusion on labelled queries before production use

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE). Copyright holder as stated in the LICENSE file.

Maintainer: Muhammad Rauf. Related work: https://muhammadrauf.com/ai-solutions/
