---
title: "vllm-xla-bench"
summary: "Single-variable goodput benchmarking harness comparing vLLM-CUDA, vLLM-TPU, and MaxText-on-vLLM under strict TTFT and ITL SLOs, presented at OpenXLA Summer DevLab 2026."
tags:
- LLM Serving
- TPU
- OpenXLA
- Benchmarking
- Open Source
date: "2026-06-25"
reading_time: false
featured: false

links:
- icon: github
  icon_pack: fab
  name: GitHub
  url: https://github.com/rabimba/vllm-xla-bench
- icon: newspaper
  icon_pack: fas
  name: Blog Post
  url: /blog/the-throughput-trap-benchmarking-vllm/
- icon: calendar
  icon_pack: fas
  name: DevLab Talk
  url: /events/openxla-devlab-summer-2026-vllm-on-xla/
---

`vllm-xla-bench` isolates the "throughput trap" in LLM serving evaluations by measuring **goodput**—requests per second meeting both Time-to-First-Token (TTFT) and Inter-Token Latency (ITL) Service Level Objectives—while holding model weights, prompt lengths, and concurrency profiles constant.

- **Cross-backend parity**: Benchmarks `vLLM-CUDA`, `vLLM-TPU`, and `MaxText-on-vLLM` through a single reproducible workload driver.
- **SLO-aware telemetry**: Captures tail P95/P99 latency curves alongside raw token throughput so compilation warm-up, XLA shape padding, and KV-cache contention show up directly in serving capacity metrics.
- **OpenXLA DevLab 2026 companion**: Built for the *vLLM on XLA* deep-dive session at OpenXLA Summer DevLab 2026.
