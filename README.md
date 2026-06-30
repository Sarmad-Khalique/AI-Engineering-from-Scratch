# AI Engineering From Scratch

A hands-on learning repository where I build core AI/ML and AI systems concepts from first principles.

The goal of this repo is not just to use AI libraries, but to understand how AI systems work under the hood — starting from basic text processing and gradually moving toward search, embeddings, vector databases, RAG, agents, and production AI system design.

## Why this repo exists

As a Full Stack Engineer working with AI-powered products, I wanted to go deeper than API usage.

This repo documents my journey from:

* Traditional software engineering
* Text processing
* Search and matching systems
* Classical machine learning
* Embeddings and semantic search
* LLM-powered applications
* Production AI system design

Each module includes explanations, code, tests, and practical examples.

## Repository Structure

```text
AI-Engineering-From-Scratch/
│
├── 01-text-normalization/
│   └── text_matching/
│       ├── normalizer.py
│       └── test_normalizer.py
│
├── 02-alias-matching/
├── 03-fuzzy-matching/
├── 04-tfidf/
├── 05-embeddings/
├── 06-vector-search/
├── 07-rag/
├── 08-agents/
├── 09-llm-systems/
│
└── README.md
```

## Current Progress

### 01 — Text Normalization

Text normalization is the first step in many AI and search systems.

Before using ML models, embeddings, or LLMs, raw user input should often be cleaned and standardized.

Example:

```text
"Hi, could you please get me a cup of coffee?"
```

becomes:

```text
"a cup of coffee"
```

This module currently handles:

* Lowercasing
* Removing punctuation
* Removing filler words / phrases
* Removing extra whitespace
* Preparing user text for downstream matching

## Learning Principles

For every concept, I try to answer:

1. What problem does this solve?
2. Why was this technique invented?
3. When should I use it?
4. When should I avoid it?
5. How does it work internally?
6. How would I use it in a real production system?

## Long-Term Goal

By the end of this repository, I want to have built a complete AI-powered matching and retrieval system from scratch, including:

* Text normalization
* Alias matching
* Fuzzy matching
* TF-IDF search
* Embedding-based semantic search
* Vector search
* RAG pipeline
* Evaluation and production considerations

## Tech Stack

Initial modules use plain Python to focus on fundamentals.

Later modules may include:

* Python
* NumPy
* scikit-learn
* FastAPI
* Sentence Transformers
* FAISS / vector search libraries
* OpenAI / LLM APIs
* Docker

## Status

This is an active learning repository.

I am building it step by step while studying AI/ML systems deeply from the ground up.
