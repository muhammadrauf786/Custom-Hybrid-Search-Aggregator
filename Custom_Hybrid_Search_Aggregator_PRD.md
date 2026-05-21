# Product Requirements Document (PRD)

**Project Title:** Python Custom Search Aggregator (Custom Hybrid Search Aggregator)
**Category:** Python & Go - Advanced AI & Custom Engines
**Target Audience:** Information Retrieval Engineers.

## 1. Executive Summary & Objective
A RAG system often queries multiple data sources (e.g., Vector DB for semantic search, ElasticSearch for keyword search). This project implements a Python class that aggregates search results from multiple simulated external sources, normalizes their scores, and ranks them to return the top `k` unified results.

## 2. Core Features & Capabilities
- **Multi-Source Aggregation:** Takes input from multiple "search providers".
- **Score Normalization:** Normalizes scores from different domains (e.g., 0-1 from vector search, 0-100 from BM25) into a unified 0-1 scale.
- **Weighted Ranking:** Applies a weight to each source's score to prioritize semantic vs. keyword matching.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `typing`

### 3.1 Required Directory Structure
```text
Custom_Hybrid_Search_Aggregator/
├── Custom_Hybrid_Search_Aggregator_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── aggregator.py
└── tests/
    └── test_aggregator.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** AI Information Retrieval.
- **Commit Strategy:** 
  - `init search aggregator project`
  - `implement min-max score normalization`
  - `add weighted merging logic and tests`

## 5. Security & Edge Cases
- **Missing Data:** Safely handles empty result lists from one or all providers.
- **Identical Results:** Deduplicates items that are returned by multiple sources by combining their weighted scores.
- **Division by Zero:** Min-max scaling handles cases where all scores from a source are identical.
