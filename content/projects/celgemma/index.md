---
title: "CellGemma Perturbation Studio"
summary: "Local workstation and workbench for running Google DeepMind's 282K-vocab Gemma 4 virtual cell model (google/cellgemma-e4b) across 13 single-cell assay decoders on a 12 GB GPU."
tags:
- AI
- Computational Biology
- Gemma
- Single-Cell
- Open Source
date: "2026-12-14"
reading_time: false
featured: true

links:
- icon: github
  icon_pack: fab
  name: GitHub
  url: https://github.com/rabimba/celgemma
- icon: newspaper
  icon_pack: fas
  name: "Part 1 (Architecture)"
  url: /blog/cellgemma-perturbation-studio-running/
- icon: newspaper
  icon_pack: fas
  name: "Part 2 (Use Cases)"
  url: /blog/7-practical-ways-to-use-cellgemma/
---

CellGemma Perturbation Studio wraps Google DeepMind's `google/cellgemma-e4b` biological foundation model in an interactive local workstation for drug screens, CRISPR perturbation modeling, and cross-species exploration.

- **12 GB consumer GPU execution**: Runs the 282K-vocabulary Gemma 4 virtual cell model across 13 assay decoders on a single 12 GB laptop or desktop GPU without cloud cluster dependencies.
- **Three role-tailored personas & Guide**: Switches cleanly between **Explorer**, **Biologist**, and **Researcher** workflows, backed by an integrated `? Guide` sidearm explaining assay parameters and metrics.
- **Cross-species ortholog translation**: Maps mouse MGI identifiers to human HGNC orthologs on the fly so preclinical mouse perturbations can be evaluated alongside human reference assays.
- **Custom Stage 2 assay calibration & benchmarks**: Supports calibrating new experimental readouts and running side-by-side ML perturbation benchmarks against held-out cell states.
