---
title: 'Build an Agentic AI Application with Google ADK and Gemini'
event: AI Night with Google, Oracle, PayPal, and Snowflake (DeepStation × AICamp)
location: AI Center, Miami Dade College (Wolfson Campus), Miami, FL
summary: 'Live tech talk and demo at DeepStation AI Night in Miami: building a local-first agentic coffee recommendation app with Google ADK and Gemma 4, alongside speakers from Oracle and Snowflake.'
abstract: 'Live tech talk and demo at DeepStation AI Night in Miami: building a local-first agentic coffee recommendation app with Google ADK and Gemma 4, alongside speakers from Oracle and Snowflake.'
date: '2026-12-08T18:00:00-05:00'
date_end: '2026-12-08T21:30:00-05:00'
all_day: false
publishDate: '2026-12-06T00:00:00Z'
authors:
- admin
event_type: talk
tags:
- Talk
- Google ADK
- Gemini
- DeepStation
- '2026'
featured: true
links:
- name: Event (Luma)
  url: https://luma.com/deepstation-snowflake
- name: Interactive Deck
  url: https://rabimba.fyi/GDE-ML-Artifacts/talks/Coffee-Recommendation-Agent-Miami/slides/index.html
- name: Talk Companion
  url: https://rabimba.fyi/GDE-ML-Artifacts/talks/Coffee-Recommendation-Agent-Miami/
- name: Codelab
  url: https://codelabs.developers.google.com/codelabs/cloud-run/build-streamlit-rag-agent-google-adk-cloud-run
- name: Code
  url: https://github.com/rabimba/GDE-ML-Artifacts/tree/main/talks/Coffee-Recommendation-Agent-Miami
---

An 18-slide talk built around a working demo: a **Coffee Recommendation Agent** that runs fully on stage hardware, then deploys to the cloud unchanged.

The stack, all live-coded and inspected on stage:

- **Local-first LLM serving**: Gemma 4 (`gemma4:latest`) through Ollama behind Google ADK's `LiteLlm` bridge, with a one-flag override to Gemini 3.5 Flash on Vertex AI — the agent code never changes.
- **Tool use and semantic search**: a `get_menu()` JSON tool and a `search_menu_semantic()` tool backed by `nomic-embed-text` embeddings (768-d) in a local SQLite twin of Firestore Vector Search with cosine ranking.
- **Event X-Ray console**: a Streamlit "behind-the-scenes" panel streaming ADK runner events in real time, so the audience watches the router pick tools as the agent thinks.
- **Cloud Run twin**: the same agent behind FastAPI, with a zero-restart menu hot-add endpoint — new drinks become searchable the moment they are POSTed.

Based on the official Google codelab *Deploy a RAG AI Agent in Streamlit using Google ADK and Cloud Run*, reworked for a no-Wi-Fi stage. The full kit — deck, runbook, and source — is linked above.
