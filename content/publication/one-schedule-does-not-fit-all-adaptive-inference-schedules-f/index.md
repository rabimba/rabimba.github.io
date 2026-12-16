---
title: 'One Schedule Does Not Fit All: Adaptive Inference Schedules for Diffusion
  Language Models'
authors:
- Rabimba Karanjai
- Linsey Pang
- Hemanth Hegadehalli Madhavarao
- Richard Williamson
- Uma Kona
- Prakhar Mehrotra
date: '2026-11-19T00:00:00Z'
doi: ''
publishDate: '2026-11-19T00:00:00Z'
publication_types:
- '3'
status: under-review
publication: ICLR 2027 (Under Review)
publication_short: ICLR 2027 (Under Review)
abstract: 'Diffusion language models typically use a fixed denoising schedule across workloads. We show that the cheapest schedule that preserves quality depends on the task, model, and sampler. We propose Task-Calibrated Denoising Allocation (TCDA), a deployment rule with an explicit error guarantee. Given candidate samplers, paired calibration data, a utility tolerance, and guardrails against degeneration, TCDA uses simultaneous one-sided bootstrap bounds to certify which candidates meet both criteria, deploying the cheapest certified candidate or falling back to the full schedule. Across seven datasets and two model families, TCDA certifies reductions in denoiser evaluations by factors of 3.4 on XSum and 2.0 on WMT14 for ELF-B; 8.0 on WMT14 and 4.1 on GSM8K for LLaDA-8B; and 1.33 on OpenWebText for ELF-M/L. A validation protocol fixed before generation confirmed every selection on fresh seeds; across 500 calibration splits, false certification remained below 2% at a nominal 5% level.'
tags:
- LLMs
- Diffusion
- Inference
- First Author
featured: false
draft: false
links:
- name: DOI
  url: https://doi.org/10.48550/arXiv.2611.25895
- name: arXiv
  url: https://arxiv.org/pdf/2611.25895
- name: Scholar
  url: https://scholar.google.com/scholar?q=One%20Schedule%20Does%20Not%20Fit%20All%3A%20Adaptive%20Inference%20Schedules%20for%20Diffusion%20Language%20Models
bibtex: "@misc{karanjai2026,\n  title={One Schedule Does Not Fit All: Adaptive Inference\
  \ Schedules for Diffusion Language Models},\n  author={Karanjai, Rabimba and Pang,\
  \ Linsey and Madhavarao, Hemanth Hegadehalli and Williamson, Richard and Kona, Uma\
  \ and Mehrotra, Prakhar},\n  howpublished={arXiv preprint arXiv:2611.25895},\n \
  \ year={2026},\n  eprint={2611.25895},\n  archivePrefix={arXiv}\n}"
---

