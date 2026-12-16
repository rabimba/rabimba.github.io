---
title: 'Reasoning in Fewer Tokens: Concept-Normalized Multilingual Scratchpads and
  Reversible Model-Adaptive Reasoning Codes'
authors:
- Rabimba Karanjai
- Suryabhan Singh Hada
- Hemanth Hegadehalli Madhavarao
- Qun Gu
- Libin N. George
- Wenhuan Sun
- Neha Monga
- Richard Williamson
- Prakhar Mehrotra
date: '2026-11-20T00:00:00Z'
doi: ''
publishDate: '2026-11-20T00:00:00Z'
publication_types:
- '3'
status: preprint
publication: arXiv preprint arXiv:2611.27326
publication_short: arXiv
abstract: 'Chain-of-thought prompting significantly improves the reasoning capabilities of large language models (LLMs) but incurs high inference costs due to lengthy autoregressive decoding. While previous efficiency approaches reduce costs by discarding tokens or utilizing continuous latent representations, these lossy methods fundamentally sacrifice interpretability and auditability. We introduce a compression framework for intermediate reasoning: we apply Byte-Pair Encoding (BPE) to reasoning corpora to learn a compressed vocabulary of Private Use Area (PUA) tokens, each representing frequent semantic spans, and expand the LLM''s vocabulary accordingly; our method is lossless. Evaluated on Llama-3.1-8B, Qwen2.5-14B, and Qwen2.5-32B across four benchmarks, our method reduces total generated tokens by 14.7% on average with reasoning trace lengths dropping by up to 27.1%, at a negligible average accuracy cost of 1.6 points. The approach is orthogonal to existing lossy methods, allowing practitioners to stack lossless and lossy compression while fully preserving the transparency of LLM reasoning.'
tags:
- LLMs
- Reasoning
- Token Compression
- First Author
featured: false
draft: false
links:
- name: DOI
  url: https://doi.org/10.48550/arXiv.2611.27326
- name: arXiv
  url: https://arxiv.org/pdf/2611.27326
- name: Scholar
  url: https://scholar.google.com/scholar?q=Reasoning%20in%20Fewer%20Tokens%3A%20Concept-Normalized%20Multilingual%20Scratchpads%20and%20Reversible%20Model-Adaptive%20Reasoning%20Codes
bibtex: "@misc{karanjai2026,\n  title={Reasoning in Fewer Tokens: Concept-Normalized\
  \ Multilingual Scratchpads and Reversible Model-Adaptive Reasoning Codes},\n  author={Karanjai,\
  \ Rabimba and Hada, Suryabhan Singh and Madhavarao, Hemanth Hegadehalli and Gu,\
  \ Qun and George, Libin N. and Sun, Wenhuan and Monga, Neha and Williamson, Richard\
  \ and Mehrotra, Prakhar},\n  howpublished={arXiv preprint arXiv:2611.27326},\n  year={2026},\n  eprint={2611.27326},\n\
  \  archivePrefix={arXiv}\n}"
---

