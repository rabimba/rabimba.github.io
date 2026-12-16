---
title: "AI Race Coach (Project Koru)"
summary: "Built a real-time AI Race Coach at Sonoma Raceway with Google Developer Experts, using Antigravity, Gemini API, Gemma 4, and Jetpack Compose to process live telemetry at 100 mph."
tags:
- AI
- Racing
- Edge Computing
- Gemini
- Gemma 4
- Antigravity
date: "2026-05-01"
reading_time: false
featured: true

links:
- icon: newspaper
  icon_pack: fas
  name: Google Blog
  url: https://developers.googleblog.com/bridging-the-domain-gap-ai-race-coach-built-with-antigravity-and-gemini/
- icon: blog
  icon_pack: fas
  name: Origin Story
  url: https://blog.rabimba.fyi/2026/06/racecraft-project-koru-prologue-origin.html
- icon: terminal
  icon_pack: fas
  name: Codelab
  url: https://codelabs.developers.google.com/codelabs/trustable-at-100-mph#0
- icon: github
  icon_pack: fab
  name: GitHub
  url: https://github.com/rabimba/speedracer-AI
- icon: newspaper
  icon_pack: fas
  name: DPO Fine-Tuning
  url: /blog/racecraft-fine-tuning-gemma-4-dpo/
- name: Hugging Face
  url: https://huggingface.co/rabimba/gemma2racer
---

The AI Race Coach (Project Koru) is a real-time coaching system for motorsports, developed during the Google I/O GDE Field Test at Sonoma Raceway. The project demonstrated how agentic AI can bridge domain gaps between software engineering and racing expertise.

**Architecture:**
- **Antigravity** — stateful orchestration and telemetry ingestion
- **Gemini API** — cloud-based driver modeling and strategic insights
- **Gemma 4 12B** — on-device edge intelligence for zero-latency audio coaching
- **Jetpack Compose** — high-refresh Android dashboard for real-time visualization
- **Google ADK** — multi-agent orchestration framework
- **Custom USB Interface** — 10 Hz telemetry stream wired directly from vehicle sensors to Pixel 10

The system identified performance gains beyond human perception — including a new throttle application zone mid-corner in Turn 2 that secured a 0.1-second advantage. Featured on the Google Developers Blog and covered in my blog post *Racecraft: The Origin Story*.
