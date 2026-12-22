---
# Leave the homepage title empty to use the site title
title: ''
date: 2022-10-24
type: landing

design:
  # Default section spacing
  spacing: '3rem'

sections:
  - block: resume-biography-3
    content:
      username: admin
      text: ''
      button:
        text: Download CV
        url: uploads/resume.pdf?v=1f16b597ce3508d0445cfdf231ae1d8e
      headings:
        about: 'About Me'
        education: ''
        interests: ''
    design:
      css_class: hbx-bg-gradient
      avatar:
        size: medium
        shape: circle
  - block: markdown
    id: research-overview
    content:
      title: 'Research Overview'
      subtitle: ''
      text: |-
        I am a Staff Agentic AI Researcher at PayPal Research and a PhD graduate from the University of Houston, advised by Prof. Weidong (Larry) Shi. My research sits at the intersection of **trustworthy & verifiable AI**, **decentralized systems**, and **software security**.

        **Core research areas:**
        - **Agentic AI & Verifier-Grounded Planning** &mdash; verifier-grounded preference learning (SynPlan-R, Findings of ACL: NAACL 2027), multi-agent evaluation arenas, and 120B-parameter post-training pipelines
        - **LLM Security & Smart Contract Assurance** &mdash; passive prompt injection in security telemetry (USENIX Security 2026), agentic vulnerability repair (IEEE/ACM AIware 2025, ACM SIGSOFT Distinguished Paper Award), and formal-verifier routing
        - **Decentralized Systems & Hardware Acceleration** &mdash; decentralized infrastructure (IEEE TNSM), heterogeneous TEEs, and TPU-as-cryptographic-accelerator (HASP @ MICRO 2024, Best Paper Award)

        I am a [Google Developer Expert](https://developers.google.com/community/experts) in AI / Google Cloud (2024&ndash;present; previously Web / Chrome 2018&ndash;2024), a 3x Sui Foundation Academic Research Award recipient, and serve as Associate Chair for AAAI 2027 and ACM CSCW 2026.
    design:
      columns: '1'
  - block: markdown
    id: achievements
    content:
      title: 'Key Achievements'
      subtitle: 'A snapshot of research impact, recognition, and community contributions'
      text: |-
        <div class="achievements-grid" role="list">
        <div class="achievement-card" role="listitem">
        <div class="achievement-number">{{< stat "publications.peer_reviewed" >}}</div>
        <div class="achievement-label">Peer-Reviewed Publications</div>
        <div class="achievement-detail">{{< stat "publications.first_author" >}} as first author; published at ICLR, NeurIPS, NAACL (Findings), USENIX Security, ACM FSE, IEEE/ACM AIware, ACM SAC, IEEE ICBC — 4+ manuscripts under review</div>
        </div>
        <div class="achievement-card" role="listitem">
        <div class="achievement-number">1 + 8</div>
        <div class="achievement-label">US Patents</div>
        <div class="achievement-detail">1 granted (US11025643B2, IBM) + 8 applications filed at PayPal Research (5 first-named, incl. 1 sole inventor)</div>
        </div>
        <div class="achievement-card" role="listitem">
        <div class="achievement-number">4x</div>
        <div class="achievement-label">Research Grants</div>
        <div class="achievement-detail">$90K total as Principal Investigator — Sui Academic Research Award (2023–2025) + Grant for the Web</div>
        </div>
        <div class="achievement-card" role="listitem">
        <div class="achievement-number">{{< stat "talks" >}}</div>
        <div class="achievement-label">Invited Talks</div>
        <div class="achievement-detail">Google I/O, OSCON, NDC Sydney, FOSDEM, KubeCon, MIT, Columbia, Berkeley RDI, and more</div>
        </div>
        <div class="achievement-card achievement-award">
        <div class="achievement-icon">🏆</div>
        <div class="achievement-label">ACM SIGSOFT Distinguished Paper Award</div>
        <div class="achievement-detail">IEEE/ACM AIware 2025 — Unified agentic framework for smart-contract vulnerability repair</div>
        </div>
        <div class="achievement-card achievement-award">
        <div class="achievement-icon">🥇</div>
        <div class="achievement-label">Best Paper Award</div>
        <div class="achievement-detail">ACM/IEEE HASP @ MICRO 2024 — TPU as Cryptographic Accelerator</div>
        </div>
        <div class="achievement-card achievement-award">
        <div class="achievement-icon">🎓</div>
        <div class="achievement-label">Dan E. Wells Outstanding Dissertation Award</div>
        <div class="achievement-detail">University of Houston, Fall 2025</div>
        </div>
        <div class="achievement-card achievement-award">
        <div class="achievement-icon">⭐</div>
        <div class="achievement-label">Google Developer Expert</div>
        <div class="achievement-detail">AI / Google Cloud (2024–present) & Web / Chrome (2018–2024)</div>
        </div>
        <div class="achievement-card achievement-award">
        <div class="achievement-icon">🔥</div>
        <div class="achievement-label">NVIDIA Developer Champion</div>
        <div class="achievement-detail">Recognized for contributions to AI and GPU computing community (2026)</div>
        </div>
        </div>

        <style>
        .achievements-grid {
          display: grid;
          grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
          gap: 1rem;
          margin-top: 1.5rem;
        }
        .achievement-card {
          padding: 1.25rem;
          border: 1px solid var(--color-border, #e2e8f0);
          border-radius: 0.875rem;
          background: rgba(99, 102, 241, 0.04);
          text-align: center;
          transition: all 0.2s;
        }
        .achievement-card:hover {
          border-color: var(--color-primary, #6366f1);
          transform: translateY(-2px);
        }
        .achievement-number {
          font-size: 2rem;
          font-weight: 800;
          color: var(--color-primary, #6366f1);
          line-height: 1;
          margin-bottom: 0.35rem;
        }
        .achievement-label {
          font-size: 0.875rem;
          font-weight: 700;
          margin-bottom: 0.35rem;
        }
        .achievement-detail {
          font-size: 0.75rem;
          opacity: 0.65;
          line-height: 1.4;
        }
        .achievement-award .achievement-icon {
          font-size: 1.75rem;
          margin-bottom: 0.35rem;
        }
        .achievement-award .achievement-label {
          font-size: 0.8125rem;
        }
        </style>
    design:
      columns: '1'
  - block: collection
    id: papers
    content:
      title: Featured Publications
      count: 10
      filters:
        folders:
          - publication
        featured_only: true
    design:
      view: article-grid
      columns: 2
  - block: markdown
    id: grants
    content:
      title: 'Grants & Funding'
      subtitle: ''
      text: |-
        - **Sui Foundation Academic Research Award** (2023, 2024, 2025) &mdash; Principal Investigator, $25,000/year for research on decentralized infrastructure and smart contract security
        - **Grant for the Web** &mdash; Principal Investigator, $15,000 for advancing privacy-preserving and decentralized web technologies
        - **Google Cloud Research Innovator** (2023&ndash;2024) &mdash; Cloud credits and research support for AI/ML projects
    design:
      columns: '1'
  - block: collection
    id: projects
    content:
      title: Research Projects
      count: 9
      filters:
        folders:
          - projects
    design:
      view: article-grid
      columns: 3
  - block: markdown
    id: open-source
    content:
      title: 'Open Source'
      subtitle: 'Research code, benchmarks, and tools I build and maintain'
      text: |-
        <div class="oss-grid" role="list">
        <div class="oss-card" role="listitem">
        <div class="oss-name"><a href="https://github.com/rabimba/celgemma" target="_blank" rel="noopener">CellGemma Perturbation Studio</a></div>
        <div class="oss-desc">Local workstation for Google DeepMind&rsquo;s 282K-vocab Gemma 4 virtual cell model (google/cellgemma-e4b) across 13 assay decoders on a 12 GB GPU.</div>
        <div class="oss-meta">Python &middot; <a href="/blog/cellgemma-perturbation-studio-running/">Blog post</a></div>
        </div>
        <div class="oss-card" role="listitem">
        <div class="oss-name"><a href="/blog/duostudio-building-open-source-ai-music/">DuoStudio</a></div>
        <div class="oss-desc">Browser-native open-source AI music DAW pairing cloud Lyria 4 multi-turn arrangement with in-browser WebGPU Magenta RealTime 3 accompaniment.</div>
        <div class="oss-meta">WebGPU &middot; <a href="/blog/duostudio-building-open-source-ai-music/">Blog post</a></div>
        </div>
        <div class="oss-card" role="listitem">
        <div class="oss-name"><a href="https://github.com/rabimba/cite-track" target="_blank" rel="noopener">cite-track</a></div>
        <div class="oss-desc">Cross-platform citation and publication tracker for monitoring paper metrics, co-author links, and venue updates from your desktop.</div>
        <div class="oss-meta">Rust &middot; Desktop &amp; Menu Bar</div>
        </div>
        <div class="oss-card" role="listitem">
        <div class="oss-name"><a href="https://github.com/rabimba/ConferenceRank" target="_blank" rel="noopener">ConferenceRank</a></div>
        <div class="oss-desc">One-stop CS venue evaluation — CORE/SJR ranks, acceptance-rate trends, AoE deadlines, and venue suggester. Ships MCP server, JSON API, and agent skill for LLM consumption.</div>
        <div class="oss-meta">TypeScript &middot; <a href="https://conferencerank.rabimba.fyi/" target="_blank" rel="noopener">Live site</a></div>
        </div>
        <div class="oss-card" role="listitem">
        <div class="oss-name"><a href="https://github.com/rabimba/webai-badge" target="_blank" rel="noopener">webai-badge</a></div>
        <div class="oss-desc">End-to-end browser studio and firmware modder for the Google WebAI Summit 2026 Espruino 4-Color ePaper Badge — bit-exact 2bpp BWYR codec and WebGPU LiteRT-LM/MediaPipe pipeline.</div>
        <div class="oss-meta">JavaScript &middot; <a href="https://rabimba.fyi/webai-badge/" target="_blank" rel="noopener">Live studio</a></div>
        </div>
        <div class="oss-card" role="listitem">
        <div class="oss-name"><a href="https://github.com/rabimba/Prism" target="_blank" rel="noopener">Prism</a></div>
        <div class="oss-desc">Cross-platform (Linux &amp; macOS) local-first multimodal search engine, EmbeddingGemma 2 768-D Semantic-Space ASR, and Part-of-File containment engine in Rust.</div>
        <div class="oss-meta">Rust &middot; Multimodal Search &amp; ASR</div>
        </div>
        <div class="oss-card" role="listitem">
        <div class="oss-name"><a href="https://github.com/rabimba/drmriai" target="_blank" rel="noopener">Dr.MRI.AI</a></div>
        <div class="oss-desc">Privacy-first DICOM viewer that plans slice selection with Gemma 4 before multimodal review — ~99% fewer image tokens, fully in-browser via WebGPU.</div>
        <div class="oss-meta">TypeScript &middot; <a href="https://drmri.rabimba.fyi/" target="_blank" rel="noopener">Live demo</a></div>
        </div>
        <div class="oss-card" role="listitem">
        <div class="oss-name"><a href="https://github.com/rabimba/GDE-ML-Artifacts" target="_blank" rel="noopener">GDE-ML-Artifacts</a></div>
        <div class="oss-desc">GDE talk &amp; workshop hub: interactive decks with speaker consoles, the KubeCon 2026 FleetKV Go router, TorchTPU kernel labs, ADK agent demos, and 15 modernized Gemini/Gemma Colab notebooks.</div>
        <div class="oss-meta">Jupyter, Python &amp; Go &middot; ★ 25 &middot; <a href="https://rabimba.fyi/GDE-ML-Artifacts/" target="_blank" rel="noopener">Portal</a></div>
        </div>
        <div class="oss-card" role="listitem">
        <div class="oss-name"><a href="https://github.com/rabimba/vllm-xla-bench" target="_blank" rel="noopener">vllm-xla-bench</a></div>
        <div class="oss-desc">Single-variable benchmark harness for serving LLMs with vLLM across CUDA and OpenXLA/XLA backends — honest goodput under fixed SLOs.</div>
        <div class="oss-meta">Python &middot; presented at OpenXLA DevLab 2026</div>
        </div>
        <div class="oss-card" role="listitem">
        <div class="oss-name"><a href="https://github.com/rabimba/speedracer-AI" target="_blank" rel="noopener">speedracer-AI</a></div>
        <div class="oss-desc">The AI Race Coach Android dashboard from the Google I/O GDE Field Test — 10 Hz telemetry, Gemini reasoning, on-device Gemma 4 coaching.</div>
        <div class="oss-meta">Kotlin &middot; Jetpack Compose</div>
        </div>
        <div class="oss-card" role="listitem">
        <div class="oss-name"><a href="https://github.com/rabimba/context-contamination-usenix26" target="_blank" rel="noopener">context-contamination-usenix26</a></div>
        <div class="oss-desc">Artifacts for our USENIX Security 26 paper: the LogInject benchmark, Context Stitching attacks, and layered-defense mitigation evaluation.</div>
        <div class="oss-meta">Python &middot; USENIX Security 26</div>
        </div>
        <div class="oss-card" role="listitem">
        <div class="oss-name"><a href="https://github.com/ykro/trustable-ai-codelab" target="_blank" rel="noopener">trustable-ai-codelab</a></div>
        <div class="oss-desc">Co-authored Google codelab &ldquo;Building Trustable AI at 100 MPH&rdquo; — split-brain architecture, telemetry streaming, guardrails, and Gemini strategy layers.</div>
        <div class="oss-meta">TypeScript &middot; <a href="https://codelabs.developers.google.com/codelabs/trustable-at-100-mph" target="_blank" rel="noopener">Official codelab</a></div>
        </div>
        <div class="oss-card" role="listitem">
        <div class="oss-name"><a href="https://github.com/rabimba/torchtpu-lens" target="_blank" rel="noopener">torchtpu-lens</a></div>
        <div class="oss-desc">Interactive TorchTPU developer playground — zero-recompile serving, BF16 LoRA fine-tuning, Pallas jax_op sampler, and pure-Python visual XProf on free Colab TPUs.</div>
        <div class="oss-meta">Python &middot; <a href="/blog/torchtpu-lens-serving-lora-fine-tuning/">Blog post</a></div>
        </div>
        <div class="oss-card" role="listitem">
        <div class="oss-name"><a href="https://github.com/rabimba/fp8blockdiff" target="_blank" rel="noopener">fp8blockdiff</a></div>
        <div class="oss-desc">FP8 block-diffusion speculative decoding on Cloud TPU v7 (Ironwood) systolic arrays — TorchTPU, vllm-torchtpu, Pallas jax_op kernels, and roofline analysis.</div>
        <div class="oss-meta">Python &middot; TPU v7x</div>
        </div>
        <div class="oss-card oss-more" role="listitem">
        <div class="oss-name"><a href="https://github.com/rabimba?tab=repositories" target="_blank" rel="noopener">More on GitHub &rarr;</a></div>
        <div class="oss-desc">Research prototypes, agents, and tooling — from smart-contract security scanners to multi-agent routers.</div>
        <div class="oss-meta">github.com/rabimba</div>
        </div>
        </div>
        <style>
        .oss-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1rem; margin-top: 1.5rem; }
        .oss-card { display: flex; flex-direction: column; gap: 0.4rem; padding: 1.1rem 1.15rem; border: 1px solid var(--color-border, #e2e8f0); border-radius: 0.875rem; background: rgba(99, 102, 241, 0.04); text-decoration: none; color: inherit; transition: all 0.2s; }
        .oss-card:hover { border-color: var(--color-primary, #6366f1); transform: translateY(-2px); box-shadow: 0 8px 24px rgba(99, 102, 241, 0.10); }
        .oss-name { font-weight: 800; font-size: 0.95rem; }
        .oss-name a { color: var(--color-primary, #6366f1); text-decoration: none; }
        .oss-name a:hover { text-decoration: underline; }
        .oss-desc { font-size: 0.8125rem; opacity: 0.75; line-height: 1.45; flex-grow: 1; }
        .oss-meta { font-size: 0.72rem; opacity: 0.55; }
        .oss-meta a { color: inherit; }
        </style>
  - block: markdown
    id: gde-community
    content:
      title: 'Google Developer Expert & Community'
      subtitle: 'Giving back to the developer community'
      text: |-
        - **Google Developer Expert** in AI/ML & Cloud (previously Chrome & Web, 2018&ndash;2024) &mdash; [directory profile](https://me.developers.google.com/communities/experts?specialization=ml%2Cgcp&text=rabimba)
        - **Co-author** of Google's official [Building Trustable AI at 100 MPH](https://codelabs.developers.google.com/codelabs/trustable-at-100-mph) codelab with a global GDE cohort
        - **Workshop Instructor** at **LA Tech Week 2026** (Google for Developers & Google for Startups) alongside Kiruthika Subramani, delivering hands-on codelabs on [Location Intelligence ADK Agents with MCP](https://codelabs.developers.google.com/adk-mcp-bigquery-maps) and [Command & Control with Gemini & Antigravity](https://codelabs.developers.google.com/gemini-mcp-agy)
        - **Invited speaker** at Google I/O Field Tests (Sonoma Raceway 2026), OpenXLA DevLab Summer 2026, and the GDE Summit at Google I/O 2025
        - **Mentor & Coach** for startup founders at the **Google for Startups Accelerator** in San Francisco; Mentor, Google Solutions Challenge & Women Developer Academy (2024); Judge, MIT Solve (2020)
        - **Google Cloud Research Innovator** (2023&ndash;2024) and **Google Cloud Champions Innovator** (2023&ndash;2025)
        - **Google TPU Builders** (2026) and **NVIDIA Developer Champion** (2026); earlier **Mozilla Tech Speaker** and Mozilla Research Fellowship (2018)
  - block: collection
    content:
      title: Recent Publications
      text: ''
      filters:
        folders:
          - publication
        exclude_featured: false
    design:
      view: citation
  - block: markdown
    id: upcoming-talks
    content:
      title: 'Upcoming Talks'
      subtitle: ''
      text: |-
        {{< upcoming-talks >}}
    design:
      columns: '1'
  - block: collection
    id: talks
    content:
      title: Recent Talks
      filters:
        folders:
          - events
    design:
      view: card
  - block: collection
    id: blog
    content:
      title: Recent Blog Posts
      filters:
        folders:
          - blog
        count: 3
    design:
      view: article-grid
      columns: 3
  - block: markdown
    id: service
    content:
      title: 'Professional Service'
      subtitle: ''
      text: |-
        - **Associate Chair**, AAAI 2027 and ACM CSCW 2026; **Track Chair**, IEEE ICEDEG 2026; **Program Committee**, QNLPAI 2026
        - **Scientific Advisory Committee**, Texas Quantum Initiative (2025)
        - **Google Developer Expert**, AI / Google Cloud (2024&ndash;present) & Web / Chrome (2018&ndash;2024)
        - **Reviewer (Journals)**: PLOS One, Frontiers in Blockchain, ACM DLT, ACM TALLIP, Connection Science, ACM TWEB
        - **Reviewer (Conferences)**: CHI 2026, IEEE VR 2026, AAAI 2025, ICLR 2024, IEEE ICEDEG 2025
    design:
      columns: '1'
  - block: markdown
    id: contact
    content:
      title: 'Get in Touch'
      subtitle: ''
      text: |-
        <p style="text-align:center; max-width: 42rem; margin: 0 auto 1.25rem; opacity: 0.75;">Happy to talk about research collaborations, industry problems, talks, or the GDE program. The fastest way to reach me is email or LinkedIn.</p>
        <div class="contact-grid">
        <a class="contact-btn contact-primary" href="#" data-email-user="rabimba" data-email-domain="gmail.com">&#9993; Email</a>
        <a class="contact-btn" href="https://www.linkedin.com/in/rabimba/" target="_blank" rel="noopener">LinkedIn</a>
        <a class="contact-btn" href="https://github.com/rabimba" target="_blank" rel="noopener">GitHub</a>
        <a class="contact-btn" href="https://scholar.google.com/citations?user=PYmmdne2aRMC" target="_blank" rel="noopener">Google Scholar</a>
        </div>
        <style>
        .contact-grid { display: flex; flex-wrap: wrap; gap: 0.75rem; justify-content: center; margin-top: 1.25rem; }
        .contact-btn { display: inline-flex; align-items: center; gap: 0.4rem; padding: 0.6rem 1.3rem; border-radius: 0.6rem; border: 1px solid var(--color-border, #e2e8f0); font-weight: 600; font-size: 0.9rem; text-decoration: none; color: inherit; transition: all 0.2s; }
        .contact-btn:hover { border-color: var(--color-primary, #6366f1); color: var(--color-primary, #6366f1); transform: translateY(-2px); }
        .contact-primary { background: var(--color-primary, #6366f1); border-color: var(--color-primary, #6366f1); color: #fff; }
        .contact-primary:hover { color: #fff; opacity: 0.92; }
        </style>
---
