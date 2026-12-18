---
title: 'MoCo: Modality-Aware Decoder-Side Token Compression for Video–Audio OmniLLMs'
aliases:
- /publication/allocation-before-ranking/
authors:
- Zhenghui Guo
- Yilin Yang
- Yuanbin Man
- Miao Yin
- Weidong Shi
- Rabimba Karanjai
- Omprakash Gnawali
- Chengming Zhang
date: '2026-12-17T00:00:00Z'
doi: ''
publishDate: '2026-12-17T00:00:00Z'
publication_types:
- '1'
status: accepted
publication: International Conference on Learning Representations (ICLR 2027)
publication_short: ICLR 2027
abstract: 'Token compression in OmniLLMs is typically posed as a single saliency-ranking
  problem: score each multimodal token, keep the top-K. We argue this abstraction
  is mis-specified. The same attention score simultaneously decides two things: how
  much retained capacity each modality receives, and which tokens within a modality
  are kept. A shared top-K rule therefore inherits this audio-favoring allocation
  prior, spending retained capacity on audio before video tokens have a chance to
  compete. We propose a training-free, modality-aware decoder-side token compression
  method that first assigns explicit audio and video budgets, then performs
  allocation-normalized ranking within each modality at modality-specific shallow
  layers, significantly reducing token cost while preserving accuracy across
  audio-grounded, audio-video joint, visual-dominant, and video-centric benchmarks.'
tags:
- LLMs
- Token Compression
- Efficiency
- Multimodal
featured: true
links:
- name: arXiv
  url: https://arxiv.org/pdf/2608.01665
- name: Scholar
  url: https://scholar.google.com/scholar?q=MoCo%3A%20Modality-Aware%20Decoder-Side%20Token%20Compression%20for%20Video-Audio%20OmniLLMs
bibtex: "@inproceedings{guo2027moco,\n  title={MoCo: Modality-Aware Decoder-Side Token\
  \ Compression for Video--Audio OmniLLMs},\n  author={Guo, Zhenghui and Yang, Yilin\
  \ and Man, Yuanbin and Yin, Miao and Shi, Weidong and Karanjai, Rabimba and Gnawali,\
  \ Omprakash and Zhang, Chengming},\n  booktitle={International Conference on Learning\
  \ Representations (ICLR)},\n  year={2027},\n  eprint={2608.01665},\n  archivePrefix={arXiv}\n}"
---


