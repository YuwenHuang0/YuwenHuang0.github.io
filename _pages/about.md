---
permalink: /
title: "Yuwen Huang"
layout: splash
redirect_from:
  - /about/
  - /about.html
---

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400&display=swap" rel="stylesheet">

<style>
  :root {
    --ed-bg: #FAF8F5;
    --ed-surface: #F2EFE9;
    --ed-ink: #1C1B19;
    --ed-ink-2: #3A3835;
    --ed-muted: #6E6A63;
    --ed-accent: #003366;
    --ed-accent-hover: #001F3F;
    --ed-rule: #E4DFD7;
    --ed-serif: "Newsreader", "Source Serif 4", Georgia, serif;
    --ed-sans: "IBM Plex Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  }

  html {
    font-size: 16px !important;
    background-color: var(--ed-bg) !important;
    scroll-behavior: smooth;
  }

  body {
    background-color: var(--ed-bg) !important;
    color: var(--ed-ink-2) !important;
    font-family: var(--ed-sans) !important;
    font-size: 0.98rem !important;
    line-height: 1.6 !important;
    padding-bottom: 0 !important;
    margin: 0 !important;
  }

  #main,
  .page__footer {
    animation: none !important;
    opacity: 1 !important;
  }

  #main {
    max-width: none !important;
    margin: 0 !important;
    padding: 0 !important;
  }

  article.splash,
  article.splash .page__inner-wrap,
  .splash .page__content {
    float: none !important;
    width: 100% !important;
    max-width: none !important;
    margin: 0 !important;
    padding: 0 !important;
  }

  /* Flat warm-paper masthead */
  .masthead {
    background-color: var(--ed-bg) !important;
    border-bottom: 1px solid var(--ed-rule) !important;
    backdrop-filter: none !important;
    -webkit-backdrop-filter: none !important;
    box-shadow: none !important;
  }

  .masthead__inner-wrap {
    max-width: 800px !important;
    margin: 0 auto !important;
    padding: 0.85rem 1.5rem !important;
    font-family: var(--ed-sans) !important;
  }

  .greedy-nav {
    background: transparent !important;
  }

  .greedy-nav a {
    font-family: var(--ed-sans) !important;
    color: var(--ed-ink-2) !important;
    font-size: 0.92rem !important;
    font-weight: 400 !important;
    text-decoration: none !important;
    margin: 0 0.85rem !important;
    padding: 0.35rem 0 !important;
  }

  .greedy-nav a:hover {
    color: var(--ed-accent) !important;
    text-decoration: underline !important;
    text-decoration-color: var(--ed-accent) !important;
    text-underline-offset: 4px !important;
  }

  .greedy-nav .visible-links li:first-child a {
    font-family: var(--ed-serif) !important;
    font-size: 1.15rem !important;
    font-weight: 500 !important;
    color: var(--ed-ink) !important;
    letter-spacing: -0.01em !important;
    margin-left: 0 !important;
  }

  .greedy-nav .visible-links li:first-child a:hover {
    color: var(--ed-accent) !important;
    text-decoration: none !important;
  }

  .greedy-nav .visible-links li:last-child a {
    margin-right: 0 !important;
  }

  /* Clean warm-paper footer */
  .page__footer {
    position: static !important;
    margin-top: 0 !important;
    background-color: var(--ed-bg) !important;
    border-top: 1px solid var(--ed-rule) !important;
    color: var(--ed-muted) !important;
  }

  .page__footer footer {
    max-width: 800px !important;
    margin: 0 auto !important;
    padding: 1.35rem 1.5rem 1.85rem !important;
  }

  .page__footer-copyright,
  .page__footer-follow li {
    font-family: var(--ed-sans) !important;
    color: var(--ed-muted) !important;
  }

  .page__footer a {
    color: var(--ed-muted) !important;
    font-weight: 400 !important;
    text-decoration: underline !important;
    text-decoration-color: rgba(110, 106, 99, 0.35) !important;
    text-underline-offset: 3px !important;
  }

  .page__footer a:hover {
    color: var(--ed-accent) !important;
    text-decoration-color: var(--ed-accent) !important;
  }

  /* Editorial Home Layout */
  .ed-wrap {
    max-width: 800px;
    margin: 0 auto;
    padding: 2.6rem 1.5rem 3rem;
    font-family: var(--ed-sans);
    color: var(--ed-ink-2);
    font-size: 0.98rem;
    line-height: 1.6;
  }

  .ed-wrap a {
    color: var(--ed-accent);
    text-decoration: underline;
    text-decoration-color: rgba(0, 51, 102, 0.28);
    text-underline-offset: 3px;
    text-decoration-thickness: 1px;
    transition: color 0.15s ease, text-decoration-color 0.15s ease;
  }

  .ed-wrap a:hover {
    color: var(--ed-accent-hover);
    text-decoration-color: var(--ed-accent-hover);
  }

  .ed-intro-grid {
    display: grid;
    grid-template-columns: minmax(0, 1fr) 128px;
    gap: 2rem;
    align-items: start;
  }

  .ed-title {
    font-family: var(--ed-serif);
    font-size: 2.2rem;
    font-weight: 500;
    line-height: 1.15;
    color: var(--ed-ink);
    margin: 0 0 0.35rem;
    letter-spacing: -0.015em;
  }

  .ed-role {
    font-size: 0.96rem;
    color: var(--ed-muted);
    margin: 0 0 1rem;
  }

  .ed-role a {
    color: var(--ed-ink-2);
    text-decoration-color: rgba(58, 56, 53, 0.25);
  }

  .ed-role a:hover {
    color: var(--ed-accent);
    text-decoration-color: var(--ed-accent);
  }

  .ed-bio {
    margin: 0 0 1rem;
    color: var(--ed-ink-2);
  }

  .ed-links {
    margin: 0;
    font-size: 0.9rem;
    color: var(--ed-muted);
    line-height: 1.7;
  }

  .ed-sep {
    margin: 0 0.4rem;
    color: var(--ed-muted);
    opacity: 0.65;
  }

  .ed-portrait-wrap {
    margin-top: 0.25rem;
  }

  .ed-portrait-img {
    display: block;
    width: 128px;
    height: 152px;
    object-fit: cover;
    object-position: center 20%;
    border-radius: 3px;
    border: 1px solid var(--ed-rule);
    background-color: var(--ed-surface);
  }

  .ed-section {
    margin-top: 2.15rem;
    padding-top: 1.65rem;
    border-top: 1px solid var(--ed-rule);
  }

  .ed-section-head {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 1rem;
    margin-bottom: 0.95rem;
  }

  .ed-heading {
    font-family: var(--ed-serif);
    font-size: 1.42rem;
    font-weight: 500;
    line-height: 1.25;
    color: var(--ed-ink);
    margin: 0;
    letter-spacing: -0.01em;
    border-bottom: none;
  }

  .ed-section > .ed-heading {
    margin-bottom: 0.95rem;
  }

  .ed-more {
    font-size: 0.88rem;
    white-space: nowrap;
  }

  /* Research one-liners */
  .ed-research-list {
    list-style: none;
    margin: 0;
    padding: 0;
  }

  .ed-research-list li {
    font-size: 0.94rem;
    color: var(--ed-ink-2);
    line-height: 1.55;
  }

  .ed-research-list li + li {
    margin-top: 0.45rem;
  }

  .ed-research-list strong {
    font-weight: 600;
    color: var(--ed-ink);
  }

  /* News & Teaching rows */
  .ed-dated-list {
    list-style: none;
    margin: 0;
    padding: 0;
  }

  .ed-dated-row {
    display: grid;
    grid-template-columns: 88px minmax(0, 1fr);
    gap: 1rem;
    padding: 0.28rem 0;
    align-items: baseline;
  }

  .ed-row-date {
    font-family: var(--ed-sans);
    font-variant-numeric: tabular-nums;
    font-size: 0.86rem;
    color: var(--ed-muted);
    white-space: nowrap;
  }

  .ed-row-body {
    color: var(--ed-ink-2);
    font-size: 0.93rem;
    line-height: 1.5;
  }

  .ed-row-body strong {
    color: var(--ed-ink);
    font-weight: 600;
  }

  /* Selected Publications */
  .ed-pub-list {
    list-style: none;
    margin: 0;
    padding: 0;
  }

  .ed-pub-item {
    padding: 0.55rem 0;
  }

  .ed-pub-item + .ed-pub-item {
    border-top: 1px solid rgba(228, 223, 215, 0.55);
  }

  .ed-pub-title {
    font-family: var(--ed-serif);
    font-size: 1.04rem;
    font-weight: 500;
    color: var(--ed-ink);
    line-height: 1.35;
    margin-bottom: 0.15rem;
  }

  .ed-pub-meta {
    font-size: 0.88rem;
    color: var(--ed-muted);
    line-height: 1.45;
  }

  .ed-pub-meta .ed-me {
    font-weight: 600;
    color: var(--ed-ink);
  }

  .ed-pub-links {
    margin-left: 0.35rem;
  }

  .ed-pub-links a {
    font-size: 0.85rem;
    margin-right: 0.35rem;
  }

  /* Group */
  .ed-group-label {
    font-size: 0.88rem;
    font-weight: 600;
    color: var(--ed-ink);
    margin: 0 0 0.55rem;
  }

  .ed-group-label-spaced {
    margin-top: 1.25rem;
  }

  .ed-members-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 0.45rem 1.75rem;
  }

  .ed-member-line {
    font-size: 0.92rem;
    color: var(--ed-ink);
  }

  .ed-member-line span {
    color: var(--ed-muted);
    font-size: 0.88rem;
  }

  .ed-affiliated-line {
    margin: 0;
    font-size: 0.91rem;
    color: var(--ed-ink-2);
    line-height: 1.65;
  }

  .ed-affiliated-line span {
    color: var(--ed-muted);
  }

  /* Openings */
  .ed-positions-box {
    background-color: var(--ed-surface);
    border-left: 2px solid var(--ed-accent);
    padding: 1.05rem 1.35rem;
  }

  .ed-positions-box p {
    margin: 0 0 0.55rem;
    font-size: 0.93rem;
    line-height: 1.58;
    color: var(--ed-ink-2);
  }

  .ed-positions-box p:last-child {
    margin-bottom: 0;
  }

  .ed-positions-box strong {
    color: var(--ed-ink);
    font-weight: 600;
  }

  .ed-positions-links {
    font-size: 0.88rem;
    color: var(--ed-muted);
  }

  @media (max-width: 680px) {
    .ed-wrap {
      padding: 1.85rem 1.25rem 2.25rem;
    }

    .masthead__inner-wrap,
    .page__footer footer {
      padding-left: 1.25rem !important;
      padding-right: 1.25rem !important;
    }

    .ed-intro-grid {
      grid-template-columns: 1fr;
      gap: 1.25rem;
    }

    .ed-portrait-wrap {
      order: -1;
      margin-top: 0;
    }

    .ed-portrait-img {
      width: 112px;
      height: 132px;
    }

    .ed-title {
      font-size: 1.95rem;
    }

    .ed-dated-row {
      grid-template-columns: 1fr;
      gap: 0.1rem;
      padding: 0.35rem 0;
    }

    .ed-members-grid {
      grid-template-columns: 1fr;
      gap: 0.35rem;
    }

    .ed-positions-box {
      padding: 0.95rem 1.1rem;
    }
  }
</style>

<div class="ed-wrap">
  <section aria-label="Biography">
    <div class="ed-intro-grid">
      <div>
        <h1 class="ed-title">Yuwen Huang</h1>
        <p class="ed-role">
          Assistant Professor · <a href="https://dsa.hkust-gz.edu.cn/">DSA Thrust</a>, <a href="https://www.hkust-gz.edu.cn/">HKUST (Guangzhou)</a>
        </p>
        <p class="ed-bio">
          Assistant Professor at HKUST (Guangzhou) since May 2026. Previously a postdoc in CSE at CUHK with <a href="https://www.cse.cuhk.edu.hk/~cslui/">John C.S. Lui</a>, and Ph.D. in Information Engineering at CUHK with <a href="https://sites.google.com/site/pascalvontobel/">Pascal O. Vontobel</a>. I work on provable algorithms for graphical models, quantum information, and machine learning.
        </p>
        <p class="ed-links">
          <a href="mailto:yuwenhuang@hkust-gz.edu.cn">yuwenhuang (at) hkust-gz.edu.cn</a><span class="ed-sep">·</span>
          <a href="https://scholar.google.com/citations?user=9A1utW0AAAAJ">Google Scholar</a><span class="ed-sep">·</span>
          <a href="/cv/">CV</a><span class="ed-sep">·</span>
          <a href="/publications/">Publications</a><span class="ed-sep">·</span>
          <a href="#positions">Openings ↓</a>
        </p>
      </div>
      <div class="ed-portrait-wrap">
        <img class="ed-portrait-img" src="/images/yuwen_photo.jpg" alt="Yuwen Huang">
      </div>
    </div>
  </section>

  <section class="ed-section" id="research">
    <h2 class="ed-heading">Research</h2>
    <ul class="ed-research-list">
      <li><strong>Graphical Models</strong> — Bethe methods, graph covers, and permanent bounds for inference.</li>
      <li><strong>Quantum &amp; Tensors</strong> — Distributed quantum optimization, quantum MDPs, and qLDPC decoding.</li>
      <li><strong>Efficient ML</strong> — Provably linear-time attention, LLM pruning, and bandit learning.</li>
    </ul>
  </section>

  <section class="ed-section" id="news">
    <h2 class="ed-heading">News</h2>
    <ul class="ed-dated-list">
      <li class="ed-dated-row">
        <span class="ed-row-date">Oct 2026</span>
        <span class="ed-row-body"><a href="/publication/bethe-partition-function-graph-covers-extended">Double-edge factor graphs &amp; Bethe partition function</a> accepted to <em>IEEE TIT</em>.</span>
      </li>
      <li class="ed-dated-row">
        <span class="ed-row-date">Sep 2026</span>
        <span class="ed-row-body">Two papers accepted to <em>NeurIPS 2026</em>: <a href="/publication/block-obs-gs">Block-OBS-GS</a> &amp; <a href="/publication/parametric-bandits-coarsened-feedback">Parametric Bandits</a>.</span>
      </li>
      <li class="ed-dated-row">
        <span class="ed-row-date">Jul 2026</span>
        <span class="ed-row-body">Awarded two PI grants (Guangzhou &amp; Guangdong Education Bureaus).</span>
      </li>
      <li class="ed-dated-row">
        <span class="ed-row-date">May 2026</span>
        <span class="ed-row-body">Joined HKUST (Guangzhou) as Assistant Professor; <a href="/publication/plash-linear-attention">PLASH</a> accepted to <em>ICML 2026</em>.</span>
      </li>
      <li class="ed-dated-row">
        <span class="ed-row-date">Mar 2026</span>
        <span class="ed-row-body"><a href="/publication/scalable-distributed-quantum-optimization-factor-graph">Distributed quantum optimization</a> submitted to <em>Quantum</em> (<a href="https://arxiv.org/abs/2603.07673">arXiv</a>).</span>
      </li>
    </ul>
  </section>

  <section class="ed-section" id="publications">
    <div class="ed-section-head">
      <h2 class="ed-heading">Selected Publications</h2>
      <a class="ed-more" href="/publications/">All publications →</a>
    </div>
    <ol class="ed-pub-list">
      <li class="ed-pub-item">
        <div class="ed-pub-title">Graph-Cover-based Characterization of the Bethe Partition Function of Double-Edge Factor Graphs</div>
        <div class="ed-pub-meta">
          <span class="ed-me">Y. Huang</span>, P. O. Vontobel · <em>IEEE TIT</em>, 2026 (accepted)
          <span class="ed-pub-links"><a href="https://arxiv.org/abs/2506.16250">[arXiv]</a></span>
        </div>
      </li>
      <li class="ed-pub-item">
        <div class="ed-pub-title">Block-OBS-GS: Exact Per-Block Joint Brain Surgery with Gauss–Seidel Refinement for LLM Pruning</div>
        <div class="ed-pub-meta">
          <span class="ed-me">Y. Huang</span>, X. Pan · <em>NeurIPS 2026</em>
          <span class="ed-pub-links"><a href="/files/main_huang_pan_neurips2026.pdf">[PDF]</a><a href="/files/poster_huang_pan_neurips2026.pdf">[Poster]</a></span>
        </div>
      </li>
      <li class="ed-pub-item">
        <div class="ed-pub-title">Near-Optimal Learning in Parametric Bandits with Action-Dependent Coarsened Feedback</div>
        <div class="ed-pub-meta">
          Z. Li, M. Liu, <span class="ed-me">Y. Huang</span>, C. Wen, J. Su, C. Tian, S. Qin, J. C.S. Lui · <em>NeurIPS 2026</em>
        </div>
      </li>
      <li class="ed-pub-item">
        <div class="ed-pub-title">PLASH: Provably Linear-Time Attention with Selective Higher-Order Feature Sketching</div>
        <div class="ed-pub-meta">
          <span class="ed-me">Y. Huang</span>, X. Pan · <em>ICML 2026</em>
          <span class="ed-pub-links"><a href="/files/main_huang_pan_icml2026.pdf">[PDF]</a><a href="/files/poster_huang_pan_icml2026.pdf">[Poster]</a></span>
        </div>
      </li>
      <li class="ed-pub-item">
        <div class="ed-pub-title">A Scalable Distributed Quantum Optimization Framework via Factor Graph Paradigm</div>
        <div class="ed-pub-meta">
          <span class="ed-me">Y. Huang</span>, X. Lin, B. Luo, J. C.S. Lui · <em>Quantum</em> (submitted, 2026)
          <span class="ed-pub-links"><a href="https://arxiv.org/abs/2603.07673">[arXiv]</a></span>
        </div>
      </li>
      <li class="ed-pub-item">
        <div class="ed-pub-title">Quantum Algorithms for Finite-Horizon Markov Decision Processes</div>
        <div class="ed-pub-meta">
          B. Luo, <span class="ed-me">Y. Huang</span>, J. Allcock, X. Lin, S. Zhang, J. C.S. Lui · <em>ICML 2025</em>
          <span class="ed-pub-links"><a href="https://arxiv.org/abs/2508.05712">[arXiv]</a></span>
        </div>
      </li>
      <li class="ed-pub-item">
        <div class="ed-pub-title">Degree-M Bethe and Sinkhorn Permanent Based Bounds on the Permanent of a Non-Negative Matrix</div>
        <div class="ed-pub-meta">
          <span class="ed-me">Y. Huang</span>, N. Kashyap, P. O. Vontobel · <em>IEEE TIT</em>, 2024
          <span class="ed-pub-links"><a href="https://arxiv.org/abs/2306.02280">[arXiv]</a></span>
        </div>
      </li>
    </ol>
  </section>

  <section class="ed-section" id="teaching">
    <h2 class="ed-heading">Teaching</h2>
    <ul class="ed-dated-list">
      <li class="ed-dated-row">
        <span class="ed-row-date">Fall 2026</span>
        <span class="ed-row-body"><strong>DSAA 4011</strong> Advanced Machine Learning &amp; Deep Learning · <a href="/dsaa4011/">Course page</a></span>
      </li>
    </ul>
  </section>

  <section class="ed-section" id="group">
    <h2 class="ed-heading">Group</h2>
    <h3 class="ed-group-label">Current</h3>
    <div class="ed-members-grid">
      <div class="ed-member-line">Siyang Wu <span>· Ph.D. (incoming, SDU)</span></div>
      <div class="ed-member-line">Zhaojia Wang <span>· Ph.D. (incoming, Münster)</span></div>
      <div class="ed-member-line">Hujingyue Wang <span>· RA (HKUST)</span></div>
      <div class="ed-member-line">Deyun Zhang <span>· RA (SUSTech)</span></div>
    </div>

    <h3 class="ed-group-label ed-group-label-spaced">Affiliated</h3>
    <p class="ed-affiliated-line">
      <a href="https://liumaoli.me/">Maoli Liu</a> <span>(CUHK)</span><span class="ed-sep">·</span>
      <a href="https://sites.google.com/view/michael-shiu">Chun Hei Shiu</a> <span>(UBC)</span><span class="ed-sep">·</span>
      <a href="https://zeyuzhangzyz.github.io/">Zeyu Zhang</a> <span>(CUHK)</span><span class="ed-sep">·</span>
      Yu Jiang <span>(CUHK)</span><span class="ed-sep">·</span>
      Yingxian Hui <span>(CUHK-SZ)</span>
    </p>
  </section>

  <section class="ed-section" id="positions">
    <h2 class="ed-heading">Openings</h2>
    <div class="ed-positions-box">
      <p>
        Recruiting <strong>Ph.D. students, RAs, and Postdocs</strong> at HKUST (Guangzhou) with full tuition and competitive stipend. Strong backgrounds in math, physics, information theory, or ML theory are welcome—email <a href="mailto:yuwenhuang@hkust-gz.edu.cn">yuwenhuang (at) hkust-gz.edu.cn</a> with CV and transcripts.
      </p>
      <p class="ed-positions-links">
        <a href="https://dsa.hkust-gz.edu.cn/">DSA Thrust</a><span class="ed-sep">·</span>
        <a href="https://www.hkust-gz.edu.cn/academics/hubs-and-thrust-areas/information-hub/">Info Hub</a><span class="ed-sep">·</span>
        <a href="https://www.hkust-gz.edu.cn/">HKUST (GZ)</a>
      </p>
    </div>
  </section>
</div>
