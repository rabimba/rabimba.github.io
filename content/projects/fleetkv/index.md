---
title: "FleetKV — KV-Aware Routing for Agent Fleets"
summary: "Go router for the Gateway API Inference Extension that stops prefix-cache stampedes: ZeroMQ KV-events radix indexing plus an HBM block-fit gate, paired with vllm-torchtpu disaggregated serving on GKE Cloud TPU v6e."
tags:
- Kubernetes
- LLM Serving
- TPU
- Open Source
date: "2026-11-16"
reading_time: false
featured: false

links:
- icon: github
  icon_pack: fab
  name: GitHub
  url: https://github.com/rabimba/GDE-ML-Artifacts/tree/main/talks/KubeCon26
- icon: newspaper
  icon_pack: fas
  name: Blog Post
  url: /blog/surviving-agentic-fork-storms-on-cloud/
- name: Interactive Deck
  url: https://rabimba.fyi/GDE-ML-Artifacts/talks/KubeCon26/slides/index.html
---

Chatbot traffic is linear; autonomous agent traffic is tree-structured. When an incident orchestrator forks eight parallel sub-agents over a shared 20k-token prompt trunk, standard round-robin Kubernetes routing recomputes that trunk on every replica, and naive longest-prefix sticky routing sends all eight branches to the same pod until it evicts its own cache.

FleetKV is the KubeCon 2026 companion repo for *Defeating the Prefix-Cache Penalty*. It benchmarks three serving architectures under the same 64-branch fork-storm workload:

1. **Stage 1 — Stateless round-robin**: every replica recomputes the shared trunk; prefill bursts stall co-located decode past 115 ms P99 ITL.
2. **Stage 2 — Naive prefix-sticky routing**: `argmax` matching herds all branches onto one pod and LRU-evicts the shared parent before the join turn.
3. **Stage 3 — FleetKV fit-aware tree router**: a Go 1.23 `ext_proc` server for the Gateway API Inference Extension with a ZeroMQ KV-events radix indexer and an HBM block-fit admission gate, fronting an `llm-d` `DisaggregatedSet` of `vllm-torchtpu` workers on Cloud TPU v6e with 48 GiB Tier-2 host-DRAM KV offload.

The same compiled router and benchmark client run against two backends: production GKE manifests, and a local trace-calibrated digital twin (Envoy + eight ASGI SSE workers with deterministic HBM/DRAM block tables) for laptop rehearsal.
