# Custom Hybrid Search Aggregator

![License](https://img.shields.io/badge/license-MIT-blue.svg)

This repository implements a lightweight **Hybrid Search Aggregator** in Python. In advanced Retrieval-Augmented Generation (RAG) systems, it is common to query multiple indices (e.g., semantic vector databases and BM25 keyword databases) simultaneously. This tool accepts raw scores from multiple providers, normalizes them via Min-Max scaling, applies source-specific weights, and deduplicates identical results to return a unified ranked list.

> **White-Hat Educational Disclaimer:** This tool is purely for educational backend engineering and complies fully with GitHub's Terms of Service and Community Guidelines. 

## Features
- **Min-Max Normalization:** Safely converts arbitrary score ranges (e.g., vector cosine vs. elasticsearch BM25) into a comparable 0.0 to 1.0 scale.
- **Weighted Merging:** Allows you to prioritize one search backend over another (e.g., 70% semantic, 30% keyword).
- **Deduplication:** Aggregates scores if the same document is found by multiple sources.

## Setup
1. Clone the repository.
2. Install `pytest`:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the script to see an example aggregation:
```bash
python src/aggregator.py
```

Run tests using:
```bash
pytest tests/
```

## License
MIT License. See the `LICENSE` file for details.
