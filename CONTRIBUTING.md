# Contributing

Thanks for your interest in the Custom Hybrid Search Aggregator.

## Setup

- Python 3.9 or newer
- Clone the repo and run `python -m unittest discover -s tests -v`

## Process

- Open an issue first for fusion method changes, weight validation, or API shape changes.
- Every behaviour change needs tests, including single result sources, missing weights, negative top_k, and non finite scores.
- Ranking claims need evaluation evidence: labelled queries and recall at k, not demo output.
- Standard library only unless a dependency is clearly justified.
- One focused change per pull request, with test output in the description.
