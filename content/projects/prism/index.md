---
title: "Prism"
summary: "Local-first multimodal search engine in 100% Rust: one shared 768-D EmbeddingGemma 2 space for text, code, documents, images, audio and video, plus Semantic-Space ASR and part-of-file containment verification."
tags:
- Rust
- Multimodal Search
- On-Device AI
- Open Source
date: "2026-10-13"
reading_time: false
featured: false

links:
- icon: github
  icon_pack: fab
  name: GitHub
  url: https://github.com/rabimba/Prism
---

Prism indexes folders of text, source code, notebooks, PDFs, Office documents, images, audio, and video into a single local search engine for Linux and macOS — no cloud, no external services.

- **Unified 768-D hybrid search**: EmbeddingGemma 2 (`embeddinggemma-2-Q8_0` + mmproj) puts every modality in one L2-normalized vector space, blended with FTS5 lexical matching after per-modality z-score calibration.
- **Semantic-Space ASR**: spoken 16 kHz queries embed directly into the shared space through Gemma's `mtmd` audio encoder — speech-to-intent retrieval without a separate transcription model.
- **Pillow-exact image pipeline**: a 22-bit fixed-point separable resizer aligned to the 48px patch-pooling grid, matching the Python reference embeddings to cosine ≥ 0.999.
- **Part-of-file containment**: verify that a fragment came from inside a larger document, useful for provenance and plagiarism checks.
