---
title: 'SynPlan-R: Verifier-Grounded Preference Learning for Constraint-Satisfying Planning'
authors:
- Rabimba Karanjai
- Qun Gu
- Hemanth Hegadehalli Madhavarao
- Wenhuan Sun
- Xiaojiao Yu
- Suryabhan Singh Hada
- Libin N. George
- Uma Kona
- Richard Williamson
- Linsey Pang
- Prakhar Mehrotra
date: '2026-10-06T00:00:00Z'
doi: ''
publishDate: '2026-10-06T00:00:00Z'
publication_types:
- '3'
status: under-review
publication: NAACL 2027 (Under Review)
publication_short: NAACL 2027 (Under Review)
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
featured: false
links:
- name: arXiv
  url: https://arxiv.org/pdf/2610.09219
- name: Scholar
  url: https://scholar.google.com/scholar?q=SynPlan-R%3A%20Verifier-Grounded%20Preference%20Learning%20for%20Constraint-Satisfying%20Planning
bibtex: "@misc{karanjai2026,\n  title={SynPlan-R: Verifier-Grounded Preference Learning\
  \ for Constraint-Satisfying Planning},\n  author={Karanjai, Rabimba and Gu, Qun and Madhavarao,\
  \ Hemanth Hegadehalli and Sun, Wenhuan and Yu, Xiaojiao and Hada, Suryabhan Singh\
  \ and George, Libin N. and Kona, Uma and Williamson, Richard and Pang, Linsey and\
  \ Mehrotra, Prakhar},\n  howpublished={NAACL 2027 (Under Review)},\n  year={2026},\n\
  \  eprint={2610.09219},\n  archivePrefix={arXiv}\n}"
---


