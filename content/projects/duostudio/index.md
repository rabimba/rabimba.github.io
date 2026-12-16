---
title: "DuoStudio"
summary: "Browser-native open-source AI music DAW pairing cloud Lyria 4 multi-turn song production with real-time in-browser WebGPU Magenta RealTime 3 accompaniment."
tags:
- AI
- Music
- Lyria 4
- Magenta
- WebGPU
- Open Source
date: "2026-12-15"
reading_time: false
featured: true

links:
- icon: newspaper
  icon_pack: fas
  name: Blog Post
  url: /blog/duostudio-building-open-source-ai-music/
---

DuoStudio is a browser-native AI music digital audio workstation (DAW) that combines cloud-scale studio arrangement with zero-latency local neural audio synthesis in WebGPU:

- **Cloud song architecture (`lyria-4`)**: Uses Google DeepMind's Lyria 4 on the Gemini `v1beta/interactions` API for multi-turn arrangement, prompt-guided section evolution, and drag-to-inpaint waveform editing.
- **Synced A/B parent crossfade**: Auditions regenerated regions inline against parent stems with phase-aligned A/B crossfading before committing edits to the timeline.
- **In-browser WebGPU accompaniment (`mrt3_base`)**: Runs open-weights Magenta RealTime 3 directly on client WebGPU hardware for live looping, backing accompaniment, and local iteration without round-trip latency.
- **Reproducible code export**: Exports session prompts, interaction histories, and API calls into ready-to-run Python, TypeScript, and `cURL` snippets.
