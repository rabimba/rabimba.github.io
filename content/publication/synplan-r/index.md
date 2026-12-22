---
title: 'SynPlan-R: Verifier-Grounded Preference Learning for Constraint-Satisfying Planning'
authors:
- Rabimba Karanjai
- Wenhuan Sun
- Hemanth Hegadehalli Madhavarao
- Linsey Pang
- Qun Gu
- Suryabhan Singh Hada
- Libin N. George
- Richard Williamson
- Prakhar Mehrotra
date: '2026-12-22T00:00:00Z'
doi: ''
publishDate: '2026-12-22T00:00:00Z'
publication_types:
- '1'
status: accepted
publication: 'Findings of the Association for Computational Linguistics: NAACL 2027'
publication_short: 'Findings of ACL: NAACL 2027'
aliases:
- /publication/cm-dpo-planning/
abstract: 'Direct Preference Optimization (DPO) treats all constraint violations equally:
  a $1 budget overshoot and a $1,000 overshoot induce the same training signal. It
  is also susceptible to length and style bias when preference pairs come from different
  model families. We introduce Constraint-Margin DPO (CM-DPO), which replaces DPO''s
  binary preference signal with a continuous margin derived from a deterministic symbolic
  verifier and scaled by violation severity. Hard and soft constraints are separated
  through a lexicographic objective, ensuring hard constraints are never traded off
  against preferences. To supply CM-DPO with bias-reduced training pairs, we generate
  preference data through procedurally generated constraint profiles (DCCG) and minimal-edit
  distillation from a reasoning teacher (RT-MED), within a framework we call SynPlan-R.
  On TravelPlanner, NaturalPlan, and out-of-distribution PlanBench, an 8B model fine-tuned
  with CM-DPO achieves 89.2% pass rate and 93.4% solve rate, matching multi-agent
  systems at 13x lower latency while outperforming GPT-4o on unseen Blocksworld by
  9.2 points.'
tags:
- LLMs
- Preference Optimization
- Planning
- First Author
featured: true
links:
- name: arXiv
  url: https://arxiv.org/pdf/2610.09219
- name: Scholar
  url: https://scholar.google.com/scholar?q=SynPlan-R%3A%20Verifier-Grounded%20Preference%20Learning%20for%20Constraint-Satisfying%20Planning
bibtex: "@inproceedings{karanjai2027synplanr,\n  title={SynPlan-R: Verifier-Grounded Preference Learning\
  \ for Constraint-Satisfying Planning},\n  author={Karanjai, Rabimba and Sun, Wenhuan\
  \ and Madhavarao, Hemanth Hegadehalli and Pang, Linsey and Gu, Qun and Hada, Suryabhan\
  \ Singh and George, Libin N. and Williamson, Richard and Mehrotra, Prakhar},\n \
  \ booktitle={Findings of the Association for Computational Linguistics: NAACL},\n\
  \  year={2027},\n  eprint={2610.09219},\n  archivePrefix={arXiv}\n}"
---


