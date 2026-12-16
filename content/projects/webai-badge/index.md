---
title: "WebAI Badge Studio"
summary: "Browser-based firmware studio and reverse-engineered 2bpp BWYR codec for ESP32-C3 4-color ePaper conference badges with WebSerial flashing and local WebGPU AI."
tags:
- WebGPU
- On-Device AI
- Hardware
- Open Source
date: "2026-11-21"
reading_time: false
featured: false

links:
- icon: globe
  icon_pack: fas
  name: Live Studio
  url: https://rabimba.fyi/webai-badge/
- icon: github
  icon_pack: fab
  name: GitHub
  url: https://github.com/rabimba/webai-badge
- icon: newspaper
  icon_pack: fas
  name: Blog Post
  url: /blog/webai-badge-studio-espruino-at-google/
---

WebAI Badge Studio is a zero-install web IDE and asset studio built for customizing ESP32-C3 480×800 4-color ePaper conference badges directly from Chrome:

- **Reverse-engineered 2bpp BWYR codec**: Packs 480×800 dithered black/white/yellow/red artwork into an exact 96,000-byte framebuffer layout compatible with the badge display controller.
- **WebSerial `.bootcde` firmware modding**: Connects over USB-C via WebSerial to inspect Espruino runtime state, patch `.bootcde` payloads, and deploy custom badge screens without a local toolchain.
- **Local WebGPU AI generation**: Integrates on-device WebGPU LiteRT-LM and MediaPipe pipelines so badges can be personalized offline in the browser.
