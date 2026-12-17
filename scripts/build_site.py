#!/usr/bin/env python3
"""
Static generator for aldrise.com (GitHub Pages: Aldrise/aldrise.github.io).
Generates zero-build-step pure HTML5/CSS/SVG pages with shared header, footer,
OpenGraph/Twitter cards, KaTeX math (on technical reports), sitemap.xml, and CNAME.
"""
import os
import shutil

SITE_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_URL  = "https://aldrise.com"

NAV_ITEMS = [
    ("research",    "Research",    "/research/"),
    ("releases",    "Releases",    "/releases/"),
    ("open-source", "Open source", "/open-source/"),
    ("about",       "About",       "/about/"),
    ("contact",     "Contact",     "/contact/"),
]

def render_page(*, active: str, title: str, description: str, canonical_path: str,
                body_html: str, wrap_class: str = "page-wrap", use_katex: bool = False) -> str:
    full_title = title if "ALDRISE" in title else f"{title} — ALDRISE"
    canonical = f"{BASE_URL}{canonical_path}"
    card = {
        "/": "og-v82.png",
        "/releases/": "og-v82.png",
        "/releases/v8-2/": "og-v82.png",
        "/releases/v8-1/": "og-v81.png",
        "/research/": "og-v82.png",
        "/open-source/": "og-v82.png",
        "/releases/v5-8-5/": "og-v585.png",
        "/releases/v5-9/": "og-v592.png",
    }.get(canonical_path, "og-v80.png")
    nav_links = []
    for key, label, href in NAV_ITEMS:
        cls = ' class="active"' if key == active else ""
        nav_links.append(f'<a href="{href}"{cls}>{label}</a>')
    nav_links.append('<a href="https://github.com/Aldrise" class="btn-github" target="_blank" rel="noopener">GitHub</a>')
    nav_html = "\n      ".join(nav_links)

    katex_head = ""
    if use_katex:
        katex_head = """
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous">
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" crossorigin="anonymous"
    onload="renderMathInElement(document.body,{delimiters:[{left:'$$',right:'$$',display:true},{left:'\\\\(',right:'\\\\)',display:false}]});"></script>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{full_title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{canonical}">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
  <link rel="icon" type="image/png" sizes="192x192" href="/assets/favicon-192.png">
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">

  <meta property="og:type" content="article">
  <meta property="og:site_name" content="ALDRISE">
  <meta property="og:title" content="{full_title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{BASE_URL}/assets/{card}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@AldriseAI">
  <meta name="twitter:title" content="{full_title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{BASE_URL}/assets/{card}">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;0,8..60,700;1,8..60,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/assets/style.css">{katex_head}
</head>
<body>
  <header class="site-header">
    <a href="/" class="brand-link" aria-label="ALDRISE Home">
      <img src="/assets/logo-mark.png" alt="ALDRISE mark" class="brand-mark">
      <img src="/assets/logo-wordmark.png" alt="ALDRISE" class="brand-wordmark">
    </a>
    <nav class="site-nav" aria-label="Primary">
      {nav_html}
    </nav>
  </header>

  <main class="{wrap_class}">
{body_html}
  </main>

  <footer class="site-footer">
    <div class="footer-inner">
      <div>
        <div class="footer-brand">ALDRISE</div>
        <div>Aldridge Research in Intelligent Systems Engineering</div>
        <div><a href="mailto:contact@aldrise.com">contact@aldrise.com</a></div>
      </div>
      <div>
        <div class="footer-links-row">
          <a href="/research/">Research</a>
          <a href="/releases/">Releases</a>
          <a href="/open-source/">Open source</a>
          <a href="/about/">About</a>
          <a href="/contact/">Contact</a>
        </div>
        <div class="footer-links-row">
          <a href="https://github.com/Aldrise" target="_blank" rel="noopener">GitHub</a>
          <a href="https://huggingface.co/ALDRISE" target="_blank" rel="noopener">Hugging Face</a>
          <a href="https://x.com/AldriseAI" target="_blank" rel="noopener">X</a>
        </div>
        <div>&copy; 2026 ALDRISE. Code and weights released under Apache-2.0.</div>
      </div>
    </div>
  </footer>
  <script src="/assets/site.js" defer></script>
</body>
</html>
"""

# ---------------------------------------------------------------------------
# V8.0 release information shared by the index pages and technical report
# ---------------------------------------------------------------------------
V80_TITLE = (
    "ALDRISE Engine V8.0: 15,373 tok/s Disaggregated NVFP4 Prefill, Multi-Specialist Drafter Pools, "
    "and 0.34 ms SRAM Product-of-Experts Tree Decoding for Qwen4-35B-A3B on a Single DGX Spark"
)
V80_SOURCE = "https://github.com/Aldrise/aldrise-qwen4-spark/tree/v8.0.1"
V80_FILES = "https://github.com/Aldrise/aldrise-qwen4-spark/blob/v8.0.1"
V80_WEIGHTS = "https://huggingface.co/ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121"
V80_LINKS = f"""<a href="{V80_SOURCE}" target="_blank" rel="noopener">GitHub <code>v8.0.1</code></a> &middot; <a href="{V80_WEIGHTS}" target="_blank" rel="noopener">Weights and sidecars on Hugging Face</a>"""

# ---------------------------------------------------------------------------
# V8.1 release information shared by the index pages and technical report
# ---------------------------------------------------------------------------
V81_TITLE = "ALDRISE Engine V8.1 — One binary for Qwen4-35B-A3B on DGX Spark"
V81_SOURCE = "https://github.com/Aldrise/aldrise-qwen4-spark/tree/v8.1.0"
V81_FILES = "https://github.com/Aldrise/aldrise-qwen4-spark/blob/v8.1.0"
V81_WEIGHTS = V80_WEIGHTS
V81_LINKS = f"""<a href="{V81_SOURCE}">GitHub <code>v8.1.0</code></a> &middot; <a href="{V81_WEIGHTS}">Weights on Hugging Face</a>"""
V81_FILM = """    <figure class="release-film" aria-label="ALDRISE Engine V8.1 overview">
      <video autoplay loop muted playsinline controls preload="metadata" poster="/assets/og-v81.png"><source src="/assets/aldrise-v81-release.mp4" type="video/mp4"></video>
      <figcaption>ALDRISE Engine V8.1 &middot; Silent release film &middot; <a href="/assets/aldrise-v81-release.mp4">Watch in 1080p at 60 fps</a></figcaption>
    </figure>"""

# ---------------------------------------------------------------------------
# V8.2 release information shared by the index pages and technical report
# ---------------------------------------------------------------------------
V82_TITLE = "ALDRISE Engine V8.2 — Bare-metal C++17 serving, 357M tok/s ARMv9 NEON tokenization, and TP=1..4 RDMA on DGX Spark"
V82_SOURCE = "https://github.com/Aldrise/aldrise-qwen4-spark/tree/v8.2.0"
V82_FILES = "https://github.com/Aldrise/aldrise-qwen4-spark/blob/v8.2.0"
V82_WEIGHTS = V80_WEIGHTS
V82_LINKS = f"""<a href="{V82_SOURCE}">GitHub <code>v8.2.0</code></a> &middot; <a href="{V82_WEIGHTS}">Weights on Hugging Face</a>"""
V82_FILM = """    <figure class="release-film" aria-label="ALDRISE Engine V8.2 overview">
      <video autoplay loop muted playsinline controls preload="metadata" poster="/assets/og-v82.png"><source src="/assets/aldrise-v82-release.mp4" type="video/mp4"></video>
      <figcaption>ALDRISE Engine V8.2 &middot; 1080p60 release film (unmute for audio) &middot; <a href="/assets/aldrise-v82-release.mp4">Watch full 1080p60 MP4</a></figcaption>
    </figure>"""

# ---------------------------------------------------------------------------
# Page 1: Home (/)
# ---------------------------------------------------------------------------
HOME_BODY = f"""    <div class="eyebrow-date">Qwen4-35B-A3B &middot; 1 to 4 NVIDIA DGX Sparks &middot; 1M context &middot; 0 Docker / 0 Python</div>
    <h1 class="page-title">ALDRISE Engine V8.2</h1>
    <p class="release-lead">Generate code at <strong>414.9 tok/s</strong> (<strong>437.4 tok/s</strong> across eight streams) and prefill 64K prompts at <strong>15,828 tok/s</strong> on a single NVIDIA DGX Spark—with a native C++17 HTTP/SSE stack, a <strong>357.1M tok/s</strong> ARMv9 NEON chat tokenizer, and slice-on-load scaling from 1 to 4 Sparks (<strong>551.9 tok/s</strong> at TP=4). V8.0 and V8.1 users need <strong>0 GB</strong> of new weights.</p>
    <div class="article-meta-bar">
      <a href="/releases/v8-2/"><strong>Read the V8.2 technical release notes &rarr;</strong></a>
      <a href="/open-source/">Install V8.2</a>
      <a href="{V82_SOURCE}">GitHub <code>v8.2.0</code></a>
      <a href="{V82_WEIGHTS}">Hugging Face</a>
    </div>
{V82_FILM}

    <div class="grid-2">
      <section>
        <h2>Zero-Python bare-metal serving &amp; 57 ms 434K agent turns</h2>
        <p>V8.2 replaces the containerized Python serving path with a standalone C++17 HTTP/SSE frontend (<code>build/q4_http</code>). A 64-byte single-cacheline lock-free word cache, parallel 9-core Grace ARMv9 BPE encoding, and NEON SIMD scanners encode 1M chat tokens bit-for-bit in <strong>2.80 ms</strong> (<strong>357.1M tok/s</strong>, 67&times; faster), holding warm turn-to-turn TTFT flat at <strong>~57 ms</strong> across 50-turn 434K-token coding sessions.</p>
        <p><a href="/releases/v8-2/#tokenizer">How the ARMv9 NEON tokenizer works &rarr;</a></p>
      </section>
      <section>
        <h2>0-ULP kernels &amp; unified TP=1..4 RoCE v2 scaling</h2>
        <p>16-segment outward-rounded SoA Cauchy&ndash;Schwarz <code>lm_head</code> bounds fit in <strong>15.89 MiB</strong> inside GB10&rsquo;s 24 MiB L2 cache with bit-identical teacher-forced NLL, while a single-kernel QSA <code>Top-512</code> selector removes 40 radix launches per decode step on long contexts (<strong>242&ndash;254 tok/s</strong> at 12K&ndash;47K context on one Spark). The same binary slices standard TP=1 weights on load across 1, 2, 3, or 4 Sparks over 200 Gb/s RoCE v2.</p>
        <p><a href="/releases/v8-2/#scaling">Single-Spark and multi-Spark measurements &rarr;</a></p>
      </section>
    </div>

    <h2>Earlier releases</h2>
    <p><a href="/releases/v8-1/">V8.1</a> &middot; <a href="/releases/v8-0/">V8.0</a> &middot; <a href="/releases/v5-9-2/">V5.9.2</a> &middot; <a href="/releases/v5-8-5/">V5.8.5</a> &middot; <a href="/releases/">Release archive &rarr;</a></p>
"""

# ---------------------------------------------------------------------------
# Page 2: Research (/research/)
# ---------------------------------------------------------------------------
RESEARCH_BODY = f"""    <h1 class="page-title">Research</h1>
    <p class="page-deck">How we work, what we measure, and what we threw away.</p>

    <div class="grid-2-wide-left">
      <div>
        <p>Our work sits where model architecture meets memory bandwidth. We take one model and one machine at a time and ask how close we can get to the hardware&rsquo;s limit without losing a point of measured quality.</p>
        <p>We built <a href="/releases/v8-2/"><strong>ALDRISE Engine V8.2</strong></a> for Qwen4-35B-A3B on NVIDIA DGX Spark. The model mixes recurrent and attention layers, four-stream hyper-connections, a 19 GiB embedding table, and 256 fine-grained experts. The machine has plenty of memory and very little bandwidth. Generic serving stacks struggle with that combination, which makes it a useful place to do research.</p>
      </div>
      <div>
        <div class="table-caption"><strong>Table 1.</strong> Current platform.</div>
        <table class="booktabs kv-table">
          <tbody>
            <tr><td>Machine</td><td>NVIDIA DGX Spark</td></tr>
            <tr><td>Chip</td><td>GB10 Blackwell, <code>sm_121a</code></td></tr>
            <tr><td>Memory</td><td>128 GB unified LPDDR5x</td></tr>
            <tr><td>Bandwidth</td><td>273 GB/s peak, 236 GB/s measured</td></tr>
            <tr><td>CPU</td><td>20 Grace ARMv9.2 cores (10 Cortex-X925 + 10 Cortex-A725)</td></tr>
            <tr><td>Scale-out</td><td>1 to 4 Sparks over dual-rail 200G ConnectX-7 RoCE v2</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <h2>Current release &mdash; <a href="/releases/v8-2/">ALDRISE Engine V8.2</a></h2>
    <p>V8.2 removes Docker and Python from the text critical path, introduces a 357.1M tok/s ARMv9 NEON lock-free BPE tokenizer for flat ~57 ms warm multi-turn agent TTFT out to 434K tokens, tightens exact <code>0-ULP</code> <code>lm_head</code> pruning to 16 L2-resident SoA segments, and scales a single binary across 1 to 4 Sparks with zero pre-sharded weight files.</p>
    <p>{V82_LINKS} &middot; <a href="/releases/v8-1/">V8.1 phase-routing notes</a></p>

    <h2>Architecture paper &mdash; <a href="/releases/v8-0/">ALDRISE Engine V8.0</a></h2>
    <p>How much faster can a coding agent read a repository, and what changes when it starts writing? We measure cold prefill from 8K to one million tokens, compare four resident specialist drafters with prompt-based copying, and trace how a change in the order of floating-point operations can alter a long answer even when every audited vocabulary projection agrees with BF16.</p>
    <p><a href="/releases/v8-0/">{V80_TITLE}</a>. Systems and architecture paper, December 14, 2026.</p>
    <p>{V80_LINKS}</p>

    <h2>Method</h2>
    <div class="grid-2">
      <div>
        <p><strong>Measure the whole request.</strong> We separate time to first token, post-prefill decoding and aggregate serving rates. We count a prompt as cold only when the engine reports zero cached tokens. An edit that copies existing code has its own benchmark.</p>
        <p><strong>Grade by execution.</strong> We run the programs a model writes, check formatting and test multi-turn tasks. In V8.0, both profiles found all 24 two-hop needles, but only one completed both Go tasks and all 21 statement-redaction checks.</p>
      </div>
      <div>
        <p><strong>Test what a metric can miss.</strong> We pair teacher-forced negative log-likelihood with retrieval, executable tasks and <strong>ALDRISE QuickGate</strong>. We record warnings even when the harness exits successfully.</p>
        <p><strong>Specify the reference.</strong> A vocabulary audit compares token ranks at a fixed hidden state. A separate test compares entire continuations against a single-row decoder. The <a href="/releases/v8-0/#sec-4">V8.0 verification study</a> shows why those tests can give different answers.</p>
      </div>
    </div>

    <h2>Negative results</h2>
    <p>We publish the optimizations that failed. Each one below passed perplexity or long-context retrieval checks and would have shipped silently without execution-graded evaluation.</p>

    <div class="table-wrap">
      <div class="table-caption"><strong>Table 2.</strong> Rejected during ALDRISE Engine V5.8.5 development.</div>
      <table class="booktabs">
        <thead>
          <tr>
            <th>Change</th>
            <th>Looked fine on</th>
            <th>Failed on</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>3.0-bit hyper-connections</td>
            <td>137K needle and canary checks, 8/8</td>
            <td>Competitive algorithms, 63.9% &rarr; 41.7%</td>
          </tr>
          <tr>
            <td><code>presence_penalty &gt; 0</code> during reasoning</td>
            <td>A common default of 0.5&ndash;1.5</td>
            <td>Frontend build completion, 100% &rarr; 60%</td>
          </tr>
          <tr>
            <td>2-bit experts judged by perplexity</td>
            <td>Perplexity within 0.0141 of the FP8 teacher</td>
            <td>Hard algorithmic problems, &minus;32 pp</td>
          </tr>
          <tr>
            <td>INT8 collectives across two Sparks</td>
            <td>0.3% faster on the wire</td>
            <td>Competitive coding, &minus;8.3 pp</td>
          </tr>
          <tr>
            <td>Static L2 cache carving (<code>cudaLimitPersistingL2CacheSize</code>)</td>
            <td>Isolated MoE activation hit rate in 24 MiB L2</td>
            <td>Starved <code>cuBLASLt</code> dense GEMMs (61 ms &rarr; 190 ms; replaced by 4K chunking + <code>ld.global.cs</code>)</td>
          </tr>
        </tbody>
      </table>
    </div>

    <h2>Areas</h2>
    <div class="grid-2">
      <div>
        <p><strong>ALDRISE Engine.</strong> Standalone C++17 and CUDA execution architecture compiled directly for target silicon, with zero-spill Tensor-Core kernels, CUDA graphs, and nothing between the model and the hardware.</p>
        <p><strong>Quantization.</strong> Mixed-precision recipes that protect the parts of a model that are always active and compress the parts that are sparse, including trellis-coded and incoherence-processed formats.</p>
      </div>
      <div>
        <p><strong>Speculative decoding.</strong> Neural and suffix-based proposals, tree pruning, rejection sampling and tests of numerical agreement across verification widths.</p>
        <p><strong>Long context and serving.</strong> Sparse page-summarized attention, recurrent-state snapshotting, and multi-user speculative batching that keep one desktop machine useful at 1M tokens or 64 concurrent users.</p>
      </div>
    </div>

    <h2>Publication archive</h2>
    <p><a href="/releases/v5-9/">ALDRISE Engine V5.9.2: Disaggregated prefill, NVMe prefix restore and native Anthropic streaming</a>. Release and benchmark report, December 10, 2026.</p>
    <p><a href="/releases/v5-8-5/">ALDRISE Engine V5.8.5: Breaking the 273 GB/s wall</a>. Architecture paper and technical report, December 8, 2026.</p>
"""

# ---------------------------------------------------------------------------
# Page 3: Releases Index (/releases/)
# ---------------------------------------------------------------------------
RELEASES_BODY = f"""    <h1 class="page-title">Releases</h1>
    <p class="page-deck">ALDRISE Engine releases, model-specific weight distributions, and technical reports.</p>

    <hr class="section-rule">
    <div class="eyebrow-date">December 16, 2026 &middot; Current release &middot; Technical notes</div>
    <h2 style="margin-top:4px;"><a href="/releases/v8-2/">{V82_TITLE}</a></h2>
    <p>V8.2 removes Docker and Python from the text serving path, reaches 414.9 tok/s single-stream code decode (437.4 tok/s across eight streams) and 15,828 tok/s 64K cold prefill on one DGX Spark, encodes 1M chat tokens in 2.80 ms (357.1M tok/s) for flat ~57 ms warm multi-turn TTFT out to 434K context, adds first-token chat <code>logprobs</code>, and scales a single binary across 1 to 4 Sparks over 200 Gb/s RoCE v2 (551.9 tok/s at TP=4) with 0 GB of new weights.</p>
    <p><a href="/releases/v8-2/"><strong>Read the V8.2 release notes &rarr;</strong></a> &middot; <a href="/open-source/">Installation</a> &middot; {V82_LINKS}</p>

    <h2>Release archive</h2>
    <hr class="section-rule">
    <div class="eyebrow-date">December 14, 2026 &middot; Technical notes</div>
    <h2 style="margin-top:4px;"><a href="/releases/v8-1/">{V81_TITLE}</a></h2>
    <p>V8.1 reads a cold 32K prompt at 15,663 tok/s and generates code at 276.1 tok/s. One binary switches from Top-12 reasoning to Top-8 answers. It reuses all 40 V8.0 sidecars.</p>
    <p><a href="/releases/v8-1/"><strong>Read the V8.1 release notes &rarr;</strong></a> &middot; {V81_LINKS}</p>
    <hr class="section-rule">
    <div class="eyebrow-date">December 14, 2026 &middot; Systems and architecture paper</div>
    <h2 style="margin-top:4px;"><a href="/releases/v8-0/">{V80_TITLE}</a></h2>
    <p>ALDRISE Engine V8.0 pairs 8,192-token prefill chunks with a pool of four resident drafters and a multimodal HTTP frontend. Both profiles support a 1,048,576-token window and up to eight concurrent requests on one NVIDIA DGX Spark.</p>
    <p>The default <code>standard</code> build reaches 284.97 tok/s on RigMark code and 498.29 tok/s across eight streams. The <code>precision</code> build reaches 15,373 tok/s at 64K cold prefill, scores 11/12 on SparkModelBench quality and passes 8/8 QuickGate checks at 1M.</p>
    <p><a href="/releases/v8-0/"><strong>Read the paper &rarr;</strong></a> &middot; <a href="/releases/v8-0/#reproduce">Installation</a> &middot; {V80_LINKS}</p>

    <hr class="section-rule">
    <div class="eyebrow-date">December 10, 2026 &middot; Release and benchmark report</div>
    <h2 style="margin-top:4px;"><a href="/releases/v5-9/">ALDRISE Engine V5.9.2</a></h2>
    <p>Disaggregated NVFP4 prefill reached 10,113 tok/s at 32K on a single stream. The engine restored 50K tokens from an NVMe <code>.asnap</code> file in 226.7 ms and added native Anthropic Messages streaming. The report includes the seven-lane SparkModelBench results.</p>
    <p><a href="/releases/v5-9/">Read the V5.9.2 report &rarr;</a> &middot; <a href="https://github.com/Aldrise/aldrise-qwen4-spark/tree/v5.9.2" target="_blank" rel="noopener">GitHub <code>v5.9.2</code></a></p>

    <hr class="section-rule">
    <div class="eyebrow-date">December 8, 2026 &middot; Architecture paper</div>
    <h2 style="margin-top:4px;"><a href="/releases/v5-8-5/">ALDRISE Engine V5.8.5: Breaking the 273 GB/s wall</a></h2>
    <p>The original single-Spark paper describes asymmetric quantization, neural and suffix-based drafting, and the 39.10 GiB memory budget at one million tokens. The evaluations cover cold generation, high-overlap edits, reasoning and multi-user serving.</p>
    <p><a href="/releases/v5-8-5/">Read the V5.8.5 paper &rarr;</a></p>
"""

# ---------------------------------------------------------------------------
# Page 4: Full Technical Report (/releases/v5-8-5/)
# ---------------------------------------------------------------------------
FIG1_SVG = """<svg viewBox="0 0 780 265" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="ALDRISE Engine V5.8.5 dual-path speculative and asymmetric precision pipeline">
  <style>
    .b { fill: #ffffff; stroke: #121212; stroke-width: 1.3; }
    .bh { fill: #f4f6f9; stroke: #1d4f7a; stroke-width: 1.5; }
    .t { font-family: 'Source Serif 4', Georgia, serif; font-size: 12.5px; fill: #121212; }
    .tb { font-family: 'Source Serif 4', Georgia, serif; font-size: 12.5px; font-weight: 700; fill: #121212; }
    .m { font-family: 'IBM Plex Mono', monospace; font-size: 11px; fill: #333333; }
    .a { stroke: #121212; stroke-width: 1.2; fill: none; marker-end: url(#arr); }
  </style>
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#121212"/>
    </marker>
  </defs>
  <rect class="b" x="14" y="24" width="186" height="92"/>
  <text class="tb" x="26" y="46">Path A: Dual-SAM v2.1</text>
  <text class="m" x="26" y="65">0 GiB VRAM (Edit regime)</text>
  <text class="t" x="26" y="84">Prompt + output suffix match</text>
  <text class="m" x="26" y="102">l &ge; 6 &rarr; M &le; 160 (Dirac q=1)</text>

  <rect class="b" x="14" y="144" width="186" height="98"/>
  <text class="tb" x="26" y="166">Path B: Q4-DSpark-16</text>
  <text class="m" x="26" y="185">2.70 GiB (Cold regime)</text>
  <text class="t" x="26" y="204">WideEngram-56 + INT8 Markov</text>
  <text class="m" x="26" y="222">T_draft &le; 0.50, Q4_CONF_M</text>

  <rect class="bh" x="242" y="42" width="298" height="184"/>
  <text class="tb" x="256" y="66">ALDRISE Engine Verifier (26.16 GiB)</text>
  <text class="m" x="256" y="88">&bull; Dense + 81&times; HC + 40&times; Shared: 8-bit FP8</text>
  <text class="m" x="256" y="108">&bull; 256E Routed MoE: 3.25-bpw Had-64 QTIP</text>
  <text class="m" x="256" y="128">&bull; 20B PLE Table: 4-bit Block-32 LUT (9.54G)</text>
  <text class="m" x="256" y="148">&bull; 30&times; GDN: Tree-WY fused verify &amp; rollback</text>
  <text class="m" x="256" y="168">&bull; 10&times; Full-Attn: Union NVFP4 1M QSA + FP8 KV</text>
  <text class="m" x="256" y="188">&bull; LM Head: 1-bit Sign-Sketch &rarr; 32K hot FP8</text>
  <text class="t" x="256" y="211">Single batched pass over M+1 candidates</text>

  <rect class="b" x="582" y="66" width="184" height="136"/>
  <text class="tb" x="596" y="90">0-TV Exact Rejection</text>
  <text class="m" x="596" y="111">min(1, p_qtarget / q_draft)</text>
  <text class="t" x="596" y="132">Exact w.r.t. 26.16G target:</text>
  <text class="m" x="596" y="151">T_think = 0.93 &rarr; T_code = 0.60</text>
  <text class="m" x="596" y="169">presence_penalty = 0.0</text>
  <text class="t" x="596" y="189">+1 bonus token guaranteed</text>

  <path class="a" d="M 200 70 L 240 105"/>
  <path class="a" d="M 200 192 L 240 160"/>
  <path class="a" d="M 540 134 L 580 134"/>
</svg>"""

FIG2_SVG = """<svg viewBox="0 0 780 235" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Cold decode throughput across context length from 1K to 1M tokens and concurrency from 1 to 64 streams">
  <style>
    .ax { stroke: #121212; stroke-width: 1.2; fill: none; }
    .gr { stroke: #e5e5e5; stroke-width: 1; fill: none; }
    .ln { stroke: #1d4f7a; stroke-width: 2.2; fill: none; }
    .ln2 { stroke: #121212; stroke-width: 2.2; fill: none; }
    .pt { fill: #1d4f7a; }
    .pt2 { fill: #121212; }
    .lbl { font-family: 'IBM Plex Mono', monospace; font-size: 10.5px; fill: #333333; }
    .ttl { font-family: 'Source Serif 4', Georgia, serif; font-size: 13px; font-weight: 700; fill: #121212; }
  </style>
  <text class="ttl" x="48" y="22">(a) Cold Decode vs. Context Length (0% overlap, tok/s)</text>
  <line class="gr" x1="48" y1="50" x2="364" y2="50"/>
  <line class="gr" x1="48" y1="95" x2="364" y2="95"/>
  <line class="gr" x1="48" y1="140" x2="364" y2="140"/>
  <line class="ax" x1="48" y1="38" x2="48" y2="185"/>
  <line class="ax" x1="48" y1="185" x2="368" y2="185"/>
  <text class="lbl" x="12" y="54">300</text>
  <text class="lbl" x="12" y="99">200</text>
  <text class="lbl" x="12" y="144">100</text>
  <text class="lbl" x="26" y="188">0</text>
  <polyline class="ln" points="58,46 108,90 158,88 208,87 258,86 308,100 356,130"/>
  <circle class="pt" cx="58" cy="46" r="3.5"/><text class="lbl" x="50" y="38">309</text>
  <circle class="pt" cx="108" cy="90" r="3.5"/>
  <circle class="pt" cx="158" cy="88" r="3.5"/>
  <circle class="pt" cx="208" cy="87" r="3.5"/>
  <circle class="pt" cx="258" cy="86" r="3.5"/><text class="lbl" x="242" y="76">220</text>
  <circle class="pt" cx="308" cy="100" r="3.5"/><text class="lbl" x="296" y="92">190</text>
  <circle class="pt" cx="356" cy="130" r="3.5"/><text class="lbl" x="340" y="121">122</text>
  <text class="lbl" x="46" y="204">&lt;1K</text>
  <text class="lbl" x="100" y="204">4K</text>
  <text class="lbl" x="147" y="204">16K</text>
  <text class="lbl" x="193" y="204">128K</text>
  <text class="lbl" x="243" y="204">256K</text>
  <text class="lbl" x="293" y="204">512K</text>
  <text class="lbl" x="348" y="204">1M</text>

  <text class="ttl" x="438" y="22">(b) Aggregate Decode vs. Concurrent Streams (tok/s)</text>
  <line class="gr" x1="438" y1="45" x2="758" y2="45"/>
  <line class="gr" x1="438" y1="92" x2="758" y2="92"/>
  <line class="gr" x1="438" y1="138" x2="758" y2="138"/>
  <line class="ax" x1="438" y1="38" x2="438" y2="185"/>
  <line class="ax" x1="438" y1="185" x2="762" y2="185"/>
  <text class="lbl" x="396" y="49">2000</text>
  <text class="lbl" x="396" y="96">1333</text>
  <text class="lbl" x="403" y="142">667</text>
  <text class="lbl" x="417" y="188">0</text>
  <polyline class="ln2" points="448,170 498,165 548,157 598,146 648,131 698,95 750,52"/>
  <circle class="pt2" cx="448" cy="170" r="3.5"/>
  <circle class="pt2" cx="498" cy="165" r="3.5"/>
  <circle class="pt2" cx="548" cy="157" r="3.5"/>
  <circle class="pt2" cx="598" cy="146" r="3.5"/><text class="lbl" x="586" y="137">562</text>
  <circle class="pt2" cx="648" cy="131" r="3.5"/><text class="lbl" x="635" y="122">774</text>
  <circle class="pt2" cx="698" cy="95" r="3.5"/><text class="lbl" x="678" y="86">1,290</text>
  <circle class="pt2" cx="750" cy="52" r="3.5"/><text class="lbl" x="716" y="43">1,896</text>
  <text class="lbl" x="444" y="204">1</text>
  <text class="lbl" x="494" y="204">2</text>
  <text class="lbl" x="544" y="204">4</text>
  <text class="lbl" x="594" y="204">8</text>
  <text class="lbl" x="641" y="204">16</text>
  <text class="lbl" x="691" y="204">32</text>
  <text class="lbl" x="742" y="204">64</text>
</svg>"""

REPORT_V585_BODY = r"""    <div class="eyebrow-date">Dec 8 &middot; ALDRISE Engine Technical Report</div>
    <h1 class="article-title">ALDRISE Engine V5.8.5: Breaking the 273 GB/s wall</h1>
    <p class="page-deck">309 tok/s cold code generation, 1,846 tok/s repository edits, and a 1M-token context pool for Qwen4-35B-A3B on one NVIDIA DGX Spark. Engine: ALDRISE Engine V5.8.5. Weights: Qwen4-35B-A3B-ALDRISE-SM121. Platform: 1&times; DGX Spark (GB10, sm_121a, 128 GB unified LPDDR5x at 273 GB/s peak). License: Apache-2.0.</p>

    <div class="article-meta-bar">
      <span><strong>Newer release available:</strong> <a href="/releases/v5-9/">ALDRISE Engine V5.9.2 (10,113 tok/s prefill &middot; 226.7 ms NVMe .asnap &middot; #1 SparkModelBench 96.7/100) &rarr;</a></span>
      <span><strong>GitHub:</strong> <a href="https://github.com/Aldrise/aldrise-qwen4-spark" target="_blank" rel="noopener">Aldrise/aldrise-qwen4-spark</a></span>
      <span><strong>Weights (30.5 GiB):</strong> <a href="https://huggingface.co/ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121" target="_blank" rel="noopener">Qwen4-35B-A3B-ALDRISE-SM121</a></span>
    </div>

    <h2>Summary</h2>
    <p><strong>The hardware paradox.</strong> A DGX Spark is a desktop box of about $6,500 with 128 GB of unified memory and Blackwell Tensor Cores: enough to hold a frontier 35B-parameter coding model and a whole 1,000,000-token repository at once. Its memory bus peaks at 273 GB/s (about 236 GB/s sustained on STREAM), roughly 30&times; narrower than an 8-GPU datacenter node. Out of the box, Qwen4-35B-A3B decodes at 27.3 tok/s (vLLM BF16 with disk-offloaded PLE) or 38.1 tok/s (vLLM FP8 with MTP-3).</p>

    <p><strong>Day 0 to Day 4.</strong> Two hours after Qwen4-35B-A3B launched, our standalone C++17 and CUDA 13 <strong>ALDRISE Engine</strong> reached 226.9 tok/s in 40.9 GiB, and we set a public goal: more than 300 tok/s on a single Spark with native 1M context, backed by full executable quality evaluations.</p>

    <p><strong>Where ALDRISE Engine V5.8.5 stands</strong> on one DGX Spark at TP=1, running the single default <code>Qwen4-35B-A3B-ALDRISE-SM121</code> weight distribution (26.16 GiB quantized target + 2.70 GiB drafter = 28.86 GiB resident weights; 39.10 GiB total at full 1M capacity):</p>
    <ul>
      <li><strong>Cold code generation (0% source overlap, neural drafter):</strong> 309.4 tok/s end-to-end mean across 37 multi-requirement coding tasks (11.3&times; stock vLLM BF16 and 8.1&times; stock vLLM FP8 with MTP-3), 327.2 tok/s mean on C++20, and 445.4 tok/s across 164 HumanEval+ tasks using the <code>Q4-DSpark-16</code> block-diffusion drafter.</li>
      <li><strong>Full-file and repository editing (high source overlap, suffix drafter &mdash; reported separately from cold synthesis):</strong> 1,539&ndash;1,846 tok/s decode across 2K&ndash;16K source files (55.8&ndash;82.4 tokens accepted per GPU step, 14.9&ndash;16.0 ms warm TTFT) using <code>Dual-SAM v2.1</code> at T = 0.60, plus 75&ndash;102 ms OpenAI <code>delta.tool_calls</code> SSE streaming and 111.5 ms GPU slot release on stream cancellation.</li>
      <li><strong>Native 1,000,000-token context capacity</strong> in 10.24 GiB of state (10.00 GiB FP8 KV + 0.18 GiB NVFP4 QSA index + 0.06 GiB FP32 GDN recurrent state = 39.10 GiB total active RAM): 3,441&ndash;3,942 tok/s cold prefill from 4K to 256K, a flat 208.3&ndash;233.3 tok/s cold decode band from 1K to 256K, and 2,803.8 tok/s prefill with 122.2 tok/s cold decode at 999,646 tokens. Verbatim 1M passcode retrieval passes cleanly (confirming full-window cache addressing, RoPE scaling, and QSA page selection, though needle retrieval alone does not measure multi-hop reasoning across 1M tokens).</li>
      <li><strong>A 64-user desktop server:</strong> 1,895.6 tok/s aggregate decode (1,433.7 tok/s end-to-end wall including prefill, 29.1 tok/s per user) on the default 26.16 GiB target weights, or 2,416.9 tok/s (36.1 per user) in an optional 21.53 GiB 2.01-bit QAT-LoRA mode.</li>
      <li><strong>Executable accuracy and scope of exactness:</strong> All speculative verification in ALDRISE Engine is mathematically exact (<code>0-TV</code>, zero Total-Variation divergence) <em>with respect to the loaded 26.16 GiB quantized target distribution</em>—not the unquantized ~70 GB BF16 checkpoint. Quantization fidelity is evaluated directly by execution at pass@1 (<code>presence_penalty = 0.0</code>): 93.9% HumanEval and 87.8% HumanEval+, 88.4% MBPP and 75.9% MBPP+, 80.0% (24/30) on AIME 2025 at 247.5 tok/s, 75.3% (149/198) on GPQA-Diamond under a strict 12K-token budget at 178.7 tok/s, and a 72.8% two-seed mean (69.1&ndash;76.5%) on our 81-task Python/C++20 suite versus 65.4% for our 41.69 GiB BF16-dense reference.</li>
    </ul>

    <div class="toc-box">
      <div class="toc-title">Contents</div>
      <ol>
        <li><a href="#sec-1">Why Qwen4-35B-A3B hits a wall on GB10</a></li>
        <li><a href="#sec-2">Asymmetric precision &amp; 39.10 GiB 1M memory budget</a></li>
        <li><a href="#sec-3">Dual-path exact (0-TV) speculative decoding</a></li>
        <li><a href="#sec-4">Tensor-Core linear attention &amp; 1M QSA context</a></li>
        <li><a href="#sec-5">Evaluation protocol &amp; single-Spark benchmark ledger</a></li>
        <li><a href="#sec-6">Optional gears &amp; negative results</a></li>
        <li><a href="#sec-7">Reproduce with ALDRISE QuickGate &amp; citation</a></li>
      </ol>
    </div>

    <h2 id="sec-1">1. Why Qwen4-35B-A3B hits a wall on GB10</h2>
    <p>Autoregressive LLM decoding on a single-user workstation is governed by memory bandwidth, not peak Tensor-Core FLOPs. Generating one token requires streaming every active parameter across the memory bus. On our previous mature <code>Qwen3.6-35B-A3B</code> engine (314&ndash;367 tok/s on one Spark), each step touched ~3B active parameters. <code>Qwen4-35B-A3B</code> introduced three architectural additions that compound directly on GB10&rsquo;s 273 GB/s unified LPDDR5x interface:</p>

    <div class="table-wrap">
      <div class="table-caption"><strong>Table 1.</strong> Architectural workload comparison between Qwen3.6-35B-A3B and Qwen4-35B-A3B on GB10.</div>
      <table class="booktabs">
        <thead>
          <tr>
            <th>Architectural Axis</th>
            <th>Qwen3.6-35B-A3B</th>
            <th>Qwen4-35B-A3B</th>
            <th>Bandwidth / Memory Impact on GB10</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Residual stream</td>
            <td>Single-stream (<code>d = 2048</code>)</td>
            <td>81&times; 4-stream Hyper-Connections (<code>4 &times; 2048</code>)</td>
            <td>4&times; wider residual state + 81 dynamic mixing stages per token</td>
          </tr>
          <tr>
            <td>Per-Layer Embeddings (PLE)</td>
            <td>None</td>
            <td>20B-parameter n-gram table (~19.1 GiB FP8 / 38.7 GiB BF16)</td>
            <td>Disk <code>mmap</code> thrashing in stock BF16 or +19.1 GiB static RAM</td>
          </tr>
          <tr>
            <td>Attention backbone (40 layers)</td>
            <td>30 Gated DeltaNet + 10 GQA</td>
            <td>30 Gated DeltaNet + 10 GQA (248,320 vocab)</td>
            <td>Sequential recurrent scan stalls prefill without chunked WY kernels</td>
          </tr>
          <tr>
            <td>Native context window</td>
            <td>262,144 tokens</td>
            <td>1,048,576 tokens (1M)</td>
            <td>20.0 GiB BF16 KV cache; ~85 ms/step linear attention scan at 1M</td>
          </tr>
        </tbody>
      </table>
    </div>

    <p>At ~236 GB/s sustained STREAM bandwidth, even an idealized 4-bit active path (~1.9 GB read per step including dense projections, 81 hyper-connections, shared experts, top-8 of 256 routed experts, and the 248K vocabulary head) has a single-token hardware ceiling near ~124 tok/s—and general-purpose serving runtimes achieve 27.3&ndash;38.1 tok/s due to kernel-launch overhead, uncoalesced MoE gathers, and PLE paging. Crossing 300 tok/s on cold code (and 1,500&ndash;1,800+ tok/s on high-overlap repository edits) requires shrinking bytes touched per step <em>and</em> verifying multiple speculative tokens in a single target pass.</p>

    <h2 id="sec-2">2. Asymmetric precision and the 39.10 GiB 1M memory budget</h2>
    <p>Uniform quantization treats every parameter identically. In a fine-grained hybrid MoE with 4-stream Hyper-Connections, parameters fall into two distinct sensitivity regimes:</p>
    <ol>
      <li><strong>The always-active spine</strong> (attention projections, 30 Gated DeltaNet state projections, 81 Hyper-Connection mixers, and 40 always-on Shared Experts) executes on 100% of tokens. Errors in the Hyper-Connection routing matrices compound across all 81 residual mixing stages.</li>
      <li><strong>The 256 sparse routed experts</strong> activate at 3.1% density per token (top-8 of 256) and are dominated by heavy-tailed outlier channels that degrade unrotated block-16 grid formats like 4.25-bpw NVFP4.</li>
    </ol>

    <p>In <code>Qwen4-35B-A3B-ALDRISE-SM121</code>, ALDRISE Engine V5.8.5 applies an asymmetric quantization recipe: we keep the entire dense spine, all 81 Hyper-Connections, and all 40 Shared Experts in custom zero-spill <strong>8-bit FP8 E4M3</strong> Tensor-Core kernels (<code>mma.sync.aligned.m16n8k32</code>, 0 bytes local-memory spill across all CUDA translation units), while rotating the 256 routed experts by randomized 64-wide Hadamard transforms into <strong>3.25-bpw QTIP</strong> (Tseng et al., 2024: 3.42-bpw on <code>gate_up_proj</code>, 2.91-bpw on <code>down_proj</code>, decoded in registers via a 16-bit shift-register Viterbi trellis). Because Hadamard incoherence processing spreads outlier channels into a near-Gaussian distribution before trellis coding, 3.25-bpw QTIP saves 4.71 GiB over unrotated 4.25-bpw NVFP4 <em>and</em> scores higher on our 81-task executable Python/C++20 benchmark (72.8% two-seed mean vs. 65.4%).</p>

    <p>To eliminate disk <code>mmap</code> paging on Qwen4&rsquo;s 20B Per-Layer Embedding table without spending 19.1 GiB, we compress PLE into a <strong>9.54 GiB 4-bit Block-32 Gaussian Lloyd-Max lookup table</strong> with FP8 row scales (post-projection cosine similarity 0.999447 against exact BF16). For the 248,320-row LM Head (~1.01 GB in BF16), a <strong>1-bit Sign-Sketch Pass-1 filter</strong> scores candidates via <code>__popc(x_sign ^ w_sign)</code> bit-planes (~31 MB) merged with a 32,768-token hot code/math vocabulary before exact FP8 scoring.</p>

    <figure class="paper-fig">
      {FIG1_SVG}
      <figcaption><strong>Figure 1.</strong> ALDRISE Engine V5.8.5 dual-path speculative architecture and asymmetric target verifier. Path A (<code>Dual-SAM v2.1</code>) accelerates high-overlap file editing; Path B (<code>Q4-DSpark-16</code>) accelerates cold synthesis and reasoning. Both verify against the loaded 26.16 GiB quantized target distribution \(p_{q\text{-target}}\) with zero Total-Variation divergence.</figcaption>
    </figure>

    <div class="table-wrap">
      <div class="table-caption"><strong>Table 2.</strong> Complete unified memory footprint on a 128 GB NVIDIA DGX Spark at full 1,048,576-token capacity (exact GiB accounting, \(1\text{ GiB} = 2^{30}\text{ B}\)).</div>
      <table class="booktabs">
        <thead>
          <tr>
            <th>Component</th>
            <th>Precision / Layout</th>
            <th class="num">Active RAM</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Dense spine (Attn + GDN + 81&times; HC + 40&times; Shared Experts + LM Head)</td>
            <td>8-bit FP8 E4M3 Tensor Core + 1-bit Sign-Sketch Pass-1</td>
            <td class="num">4.54 GiB</td>
          </tr>
          <tr>
            <td>Routed MoE (40 layers &times; 256 experts, top-8 active)</td>
            <td>3.25-bpw Hadamard-64 QTIP (<code>W13</code> 7.72 + <code>W2</code> 4.36 GiB)</td>
            <td class="num">12.08 GiB</td>
          </tr>
          <tr>
            <td>20B Per-Layer Embedding (PLE) table</td>
            <td>4-bit Block-32 Gaussian Lloyd-Max LUT + FP8 scales (0 mmap)</td>
            <td class="num">9.54 GiB</td>
          </tr>
          <tr class="highlight-row">
            <td>Subtotal: Quantized Target Model Weights</td>
            <td><code>4.54 + 12.08 + 9.54 GiB</code></td>
            <td class="num">26.16 GiB</td>
          </tr>
          <tr>
            <td>Q4-DSpark-16 + WideEngram-56 block-diffusion drafter</td>
            <td>3-bit Hadamard-32 backbone + INT8 DP4A Markov head</td>
            <td class="num">2.70 GiB</td>
          </tr>
          <tr class="highlight-row">
            <td>Subtotal: Resident Target + Drafter Weights</td>
            <td><code>26.16 + 2.70 GiB</code> (&minus;12.04 GiB vs. Day-0 40.90 GiB)</td>
            <td class="num">28.86 GiB</td>
          </tr>
          <tr>
            <td>30&times; Gated DeltaNet recurrent state</td>
            <td>Constant <code>O(1)</code> <code>[30, 32, 128, 128]</code> FP32 (60.00 MiB)</td>
            <td class="num">0.06 GiB</td>
          </tr>
          <tr>
            <td>10&times; Full-Attention 1,048,576-token KV + QSA pool</td>
            <td>10.00 GiB FP8 E4M3 KV (10,240 B/tok) + 0.18 GiB NVFP4 QSA</td>
            <td class="num">10.18 GiB</td>
          </tr>
          <tr class="highlight-row">
            <td>Total Active Footprint at Full 1,048,576-Token Capacity</td>
            <td><code>28.86 + 0.06 + 10.18 GiB</code> (leaves ~88 GiB free on 128 GB Spark)</td>
            <td class="num">39.10 GiB</td>
          </tr>
        </tbody>
      </table>
    </div>

    <h2 id="sec-3">3. Dual-path exact (0-TV) speculative decoding</h2>
    <p>Speculative decoding converts bandwidth-bound single-token vector-matrix multiplies (<code>M = 1</code>) into Tensor-Core matrix-matrix multiplies (<code>M = 8..160</code>), amortized across one read of the active target weights. ALDRISE Engine V5.8.5 pairs two workload-specialized drafters under exact rejection sampling.</p>

    <p><strong>What &ldquo;0-TV exact&rdquo; means—and what it does not mean.</strong> Throughout this report, <code>0-TV</code> denotes zero Total-Variation distance between the speculative sampler&rsquo;s output distribution and the <em>loaded 26.16 GiB quantized target model&rsquo;s distribution</em> \(p_{q\text{-target}}\) under identical temperature, <code>top_k</code>, and <code>top_p</code> settings. It guarantees that speculative acceleration introduces zero additional approximation error on top of quantization; the quantization delta between \(p_{q\text{-target}}\) and unquantized BF16 is an independent empirical question evaluated by execution in Section 5.</p>

    <h3>3.1 Cold Generation &amp; Reasoning: Q4-DSpark-16 + Proposal-Temperature Decoupling</h3>
    <p>For cold code synthesis and mathematical reasoning (0% overlap with existing files), we trained a 2.70 GiB 3-bit Hadamard-32 block-diffusion drafter (<strong>Q4-DSpark-16</strong>, building on DFlash / RadixArk block-diffusion drafting) conditioned on multi-depth target hidden states, a 56-slot prompt token window (<strong>WideEngram-56</strong>), and an 8.52 MB INT8 DP4A Markov transition table so consecutive parallel draft positions stay coherent without autoregressive draft serialism.</p>

    <p>Under high-temperature reasoning (<code>T_target = 0.93</code> or <code>1.05</code>), sampling draft proposals at the full target temperature injects excess entropy into the 3-bit drafter and collapses acceptance length. By the speculative rejection identity of Leviathan et al. (2023) and Chen et al. (2023) for proposal distribution \(q_{\text{draft}}(x)\) and quantized target distribution \(p_{q\text{-target}}(x)\):</p>

    <div class="math-block">
      $$\alpha(x) = \min\!\left(1,\; \frac{p_{q\text{-target}}(x)}{q_{\text{draft}}(x)}\right), \qquad p_{\text{res}}(x) = \frac{\max\!\big(0,\; p_{q\text{-target}}(x) - q_{\text{draft}}(x)\big)}{\sum_{v} \max\!\big(0,\; p_{q\text{-target}}(v) - q_{\text{draft}}(v)\big)}$$
    </div>

    <p>exact target distributional recovery holds for <em>any</em> positive-support proposal distribution \(q_{\text{draft}}\)—there is no requirement that \(T_{\text{draft}} = T_{\text{target}}\). Capping the drafter&rsquo;s proposal temperature at <code>T_draft = min(T_target, 0.50)</code> concentrates proposals on high-probability target modes while exact rejection + residual sampling recovers the full stochastic tail of \(p_{q\text{-target}}\), paired with confidence-paced draft lengths (<code>Q4_CONF_M</code>) calibrated to GB10&rsquo;s step-latency curve (<code>M = 4 &rarr; 8</code> adds +9.0% step time, 16.15 &rarr; 17.60 ms):</p>

    <div class="table-wrap">
      <div class="table-caption"><strong>Table 3.</strong> Proposal-temperature decoupling and 2-Phase target schedule ablation on cold high-effort reasoning + coding.</div>
      <table class="booktabs">
        <thead>
          <tr>
            <th>Target &amp; Drafter Schedule</th>
            <th class="num">Mean Accepted / Step</th>
            <th class="num">Single-Spark E2E Speed</th>
            <th class="num">Gain vs. Coupled</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Coupled <code>T_target = 1.00</code>, <code>T_draft = 1.00</code></td>
            <td class="num">3.17 tok/step</td>
            <td class="num">165.1 tok/s</td>
            <td class="num">baseline</td>
          </tr>
          <tr>
            <td>Decoupled <code>T_target = 1.00</code>, <code>T_draft &le; 0.50</code> (0-TV w.r.t. \(p_{q\text{-target}}\))</td>
            <td class="num">4.39 tok/step</td>
            <td class="num">205.5 tok/s</td>
            <td class="num">+24.5%</td>
          </tr>
          <tr class="highlight-row">
            <td>2-Phase (<code>T_think = 0.93 &rarr; T_code = 0.60</code>, <code>pp = 0</code>) + <code>T_draft &le; 0.50</code></td>
            <td class="num">5.41 tok/step</td>
            <td class="num">252.0 tok/s</td>
            <td class="num">+52.6%</td>
          </tr>
        </tbody>
      </table>
    </div>

    <p><strong>Dynamic 96K BPE sub-vocabulary extension for cold English prose.</strong> While a 32,768-token hot sub-vocabulary covers &gt;98% of code tokens, literary and historical English prose draws ~37% of words from BPE ranks 32,768&ndash;98,303 (limiting cold literary essays to 103.5 tok/s). Because <code>Q4-DSpark-16</code>&rsquo;s <code>lm_head</code> was trained frozen against Qwen4-35B&rsquo;s BF16 <code>lm_head.weight</code>, ALDRISE Engine dynamically slices rows 32,768&ndash;98,303 from the resident <code>base_dense_bf16</code> shard into warp-32 NVFP4 at startup (+0.07 GiB VRAM, zero additional disk files, calibrated &minus;0.65 out-of-Markov prior, paired with single-tile <code>M &le; 8</code> Dirac point-mass prose pacing). Cold plain-English prose throughput rises to <strong>134.5 tok/s</strong> mean decode (<strong>127.8 tok/s</strong> across historical/architectural/scientific essays; <strong>144.6 tok/s</strong> across technical &amp; product memos) under exact <code>0-TV</code> verification at <code>T = 0.60</code>.</p>

    <h3>3.2 Repository Editing Workload: Dual-SAM v2.1 Dirac Point-Mass Verification</h3>
    <p>File refactoring, patch application, and multi-turn repository edits represent a fundamentally different workload regime from cold synthesis because unmodified spans of code recur verbatim from the prompt context. Standard prompt-lookup drafters historically required greedy <code>T = 0</code> decoding. <code>Dual-SAM v2.1</code> maintains a zero-VRAM C++17 suffix automaton over generated tokens plus an exact intrusive reverse-chain 4-token hash index over prompts up to 1M tokens. Whenever a suffix match of length \(\ell \ge 6\) fires, its deterministic continuation \(c_i\) is evaluated as a <strong>Dirac point-mass proposal</strong> \(q_{\text{draft}}(x) = \mathbf{1}[x = c_i]\): at <code>T = 0.60</code>, token \(c_i\) is accepted with exact probability \(\min(1, p_{q\text{-target}}(c_i) / 1) = p_{q\text{-target}}(c_i)\), and the first rejected position samples from \(p_{\text{res}}(x) \propto \max(0, p_{q\text{-target}}(x) - \mathbf{1}[x = c_i])\). With 32-active-expert compact MoE dispatch verifying up to <code>M = 160</code> tokens in one GPU pass, repository edits sustain <strong>1,539.1&ndash;1,845.7 tok/s</strong> decode (reported separately in Table 7).</p>

    <h2 id="sec-4">4. Tensor-Core linear attention and native 1,000,000-token context</h2>
    <p>Thirty of Qwen4&rsquo;s forty layers use <strong>Gated DeltaNet (GDN)</strong> linear recurrence, while ten layers use full Grouped-Query Attention (GQA). Scaling both from 1K to 1,048,576 tokens in ALDRISE Engine required four kernel subsystems:</p>
    <ul>
      <li><strong>256-CTA Ozaki Chunk-64 WY Tensor-Core GDN Prefill:</strong> Reformulating sequential GDN state updates into Chunk-64 WY blocks evaluated on FP8/BF16 Tensor Cores raises cold prefill throughput to <strong>3,441&ndash;3,942 tok/s</strong> across 4K&ndash;256K and <strong>2,803.8 tok/s</strong> at 999,646 tokens (356.5 s cold prefill on one Spark).</li>
      <li><strong>Exact Tree-WY Fused Speculative GDN Rollback:</strong> Copying 60.0 MiB of FP32 GDN state before every speculative step would add ~0.5 ms/step. Our fused Tree-WY verification kernel evaluates all \(M+1\) draft tokens against the live recurrent state and advances <em>only</em> along the accepted prefix in place.</li>
      <li><strong>Union-Deduplicated NVFP4 1M QSA:</strong> Storing 10 full-attention layers in calibrated FP8 E4M3 requires 10.00 GiB at 1M tokens. Pairing it with a 180 MiB block-64 NVFP4 page-summary index (building on Quest, Tang et al., 2024) selects top-\(K\) pages per query head and takes the deduplicated set-union across all \(M+1\) draft positions—holding cold decode flat at <strong>208.3&ndash;233.3 tok/s</strong> from 1K through 256K and <strong>122.2 tok/s</strong> at 1M.</li>
      <li><strong>Adaptive 32-Slot (<code>512-tok + P-1</code>) GDN+KV Prefix Cache:</strong> Because recurrent GDN states cannot be sliced backward like a KV cache, ALDRISE Engine snapshots synchronized GDN+KV checkpoints at 512-token intervals plus the exact prompt boundary <code>P-1</code> (capping GPU-resident snapshots at 3 and demoting older turns to host RAM), cutting warm multi-turn TTFT to <strong>14.9&ndash;16.0 ms</strong> at 4K&ndash;16K and <strong>116.9 ms</strong> on exact-prefix hits at 1M.</li>
    </ul>

    <p><strong>Scope of 1,000,000-token validation.</strong> At 999,646 tokens, ALDRISE Engine V5.8.5 achieves 100% verbatim passcode needle retrieval across full-depth context positions. Consistent with our evaluation methodology, needle retrieval verifies that 1M KV allocation, RoPE frequency scaling, GDN recurrence, and NVFP4 QSA page selection operate end-to-end without overflow or state corruption; it should be interpreted as an infrastructure and addressing validation rather than a comprehensive measure of multi-hop reasoning degradation at 1M tokens.</p>

    <figure class="paper-fig">
      {FIG2_SVG}
      <figcaption><strong>Figure 2.</strong> Measured single-Spark scaling on default 28.86 GiB ALDRISE Engine V5.8.5 weights: (a) cold decode throughput (0% source overlap, <code>Q4-DSpark-16</code>) from &lt;1K to 1,000,000 tokens; (b) aggregate decode throughput from 1 to 64 concurrent streams.</figcaption>
    </figure>

    <h2 id="sec-5">5. Evaluation protocol and single-Spark benchmark ledger</h2>
    <p>To make every benchmark reproducible and directly comparable, Table 4 specifies the exact sampling schedules, token budgets, random seeds, and client-side timing definitions used across all single-Spark (<code>TP=1</code>) evaluations.</p>

    <div class="table-wrap">
      <div class="table-caption"><strong>Table 4.</strong> Experimental protocol, sampling schedules, output budgets, seeds, and timing definitions.</div>
      <table class="booktabs">
        <thead>
          <tr>
            <th>Parameter</th>
            <th>Specification in ALDRISE Engine V5.8.5 Evaluations</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Hardware &amp; isolation</td>
            <td>1&times; NVIDIA DGX Spark (GB10 <code>sm_121a</code>, CUDA 13.0, 10 Cortex-X925 P-cores pinned via <code>cpuset 5-9,15-19</code>), <code>TP=1</code>, <code>B=1</code> (except Table 8 concurrency sweep).</td>
          </tr>
          <tr>
            <td>Loaded build</td>
            <td>Single default 28.86 GiB configuration: 26.16 GiB target (<code>--dense-mode fp8 --lm-pass1-1bit</code> + 3.25-bpw Had-64 QTIP MoE + 4-bit PLE) + 2.70 GiB <code>Q4-DSpark-16</code> + <code>Dual-SAM v2.1</code>.</td>
          </tr>
          <tr>
            <td>Direct-code sampling (<code>enable_thinking=False</code>)</td>
            <td><code>HumanEval/+</code> &amp; <code>MBPP/+</code>: canonical greedy <code>T = 0.0</code>, <code>seed = 0</code>, max output <code>2,048</code> tokens (0 truncations). 37-task cold generation &amp; <code>Dual-SAM</code> edits: <code>T = 0.60</code>, <code>top_k = 20</code>, <code>top_p = 0.95</code>, <code>T_draft = 0.50</code>, <code>presence_penalty = 0.0</code>, <code>seed = 42</code> (cold cache cleared between tasks).</td>
          </tr>
          <tr>
            <td>Reasoning sampling (<code>enable_thinking=True</code>)</td>
            <td>2-Phase schedule: <code>T_think = 0.93</code> inside <code>&lt;think&gt;</code> (deterministic 3-step <code>T = 1.05</code> kick only on 12&times; 4-gram stall) &rarr; <code>T_code = 0.60</code> after <code>&lt;/think&gt;</code>, <code>top_k = 20</code>, <code>top_p = 0.95</code>, <code>presence_penalty = 0.0</code>, <code>T_draft &le; 0.50</code>. Budgets: <code>AIME 2025</code> = <code>28,672</code> tok (<code>seed = 42</code>, 0 truncations); <code>GPQA-Diamond</code> = strict <code>12,288</code> tok cap (<code>seed = 42</code>, unclosed chains scored incorrect, 0 retries); 81-task suite = <code>16,384</code> tok across 2 seeds (<code>42, 1234</code>); 36-task algorithms = <code>24,576</code> tok (<code>seed = 42</code>).</td>
          </tr>
          <tr>
            <td>Timing definitions</td>
            <td><strong>E2E tok/s:</strong> <code>completion_tokens / (t_last_sse_byte - t_http_post)</code> over the OpenAI HTTP interface (includes tokenization, prefill/TTFT, drafting, verification, and SSE framing). <strong>Cold Decode tok/s:</strong> <code>(completion_tokens - 1) / (t_last_token - t_first_token)</code> post-TTFT with prefix cache cleared.</td>
          </tr>
          <tr>
            <td>Stock vLLM baselines</td>
            <td>Measured on the identical DGX Spark at <code>TP=1</code>, <code>B=1</code> across the 37-task cold coding suite: stock vLLM BF16 (PLE disk <code>mmap</code>) = <code>27.3 tok/s</code>; stock vLLM FP8 + MTP-3 = <code>38.1 tok/s</code>.</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="table-wrap">
      <div class="table-caption"><strong>Table 5.</strong> Public and custom executable accuracy benchmarks (1&times; DGX Spark, TP=1, B=1, pass@1, 0-TV w.r.t. quantized target).</div>
      <table class="booktabs">
        <thead>
          <tr>
            <th>Benchmark Suite</th>
            <th class="num">Tasks</th>
            <th class="num">V5.8.5 (26.16 GiB)</th>
            <th class="num">1&times; Spark E2E</th>
            <th>Budget / Internal Reference Comparison</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>HumanEval / EvalPlus HumanEval+</td>
            <td class="num">164</td>
            <td class="num"><strong>93.9%</strong> / <strong>87.8%</strong></td>
            <td class="num"><strong>445.4 tok/s</strong></td>
            <td>2K cap; 154/164 base, 144/164 80&times; stricter EvalPlus</td>
          </tr>
          <tr>
            <td>MBPP / EvalPlus MBPP+</td>
            <td class="num">378</td>
            <td class="num"><strong>88.4%</strong> / <strong>75.9%</strong></td>
            <td class="num"><strong>194.2 tok/s</strong></td>
            <td>2K cap; 334/378 base, 287/378 35&times; stricter EvalPlus</td>
          </tr>
          <tr>
            <td>AIME 2025</td>
            <td class="num">30</td>
            <td class="num"><strong>80.0%</strong> (24/30)</td>
            <td class="num"><strong>247.5 tok/s</strong></td>
            <td>28K cap, <code>reasoning_effort=high</code>, 0 truncations</td>
          </tr>
          <tr>
            <td>GPQA-Diamond</td>
            <td class="num">198</td>
            <td class="num"><strong>75.3%</strong> (149/198)</td>
            <td class="num"><strong>178.7 tok/s</strong></td>
            <td>Strict 12,288-token cap (truncations scored wrong)</td>
          </tr>
          <tr>
            <td>Custom Python / C++20 / SQL suite</td>
            <td class="num">81</td>
            <td class="num"><strong>72.8%</strong> (69.1&ndash;76.5%)</td>
            <td class="num"><strong>280&ndash;299 tok/s</strong></td>
            <td>2-seed mean; vs. 65.4% @ 147.1 tok/s on 41.69 GiB BF16-Dense</td>
          </tr>
          <tr>
            <td>Custom competitive algorithms suite</td>
            <td class="num">36</td>
            <td class="num"><strong>63.9%</strong> (23/36)</td>
            <td class="num"><strong>268.9 tok/s</strong></td>
            <td>24K cap; vs. 66.7% (24/36) @ 134.8 tok/s on 41.69 GiB BF16-Dense</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="table-wrap">
      <div class="table-caption"><strong>Table 6.</strong> Cold prefill and cold generation throughput across context lengths (0% source overlap, <code>Q4-DSpark-16</code> drafter, TP=1, B=1).</div>
      <table class="booktabs">
        <thead>
          <tr>
            <th>Context Length (Cold Synthesis)</th>
            <th class="num">Cold Prefill (tok/s)</th>
            <th class="num">Cold TTFT</th>
            <th class="num">Warm Cache TTFT</th>
            <th class="num">Cold Decode (tok/s)</th>
            <th class="num">KV + QSA RAM</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>&lt; 1K (37-task cold code generation)</td>
            <td class="num">880&ndash;1,870</td>
            <td class="num">0.08&ndash;0.15 s</td>
            <td class="num">14.9 ms</td>
            <td class="num"><strong>309.4</strong> (327.2 C++20)</td>
            <td class="num">&lt; 0.02 GiB</td>
          </tr>
          <tr>
            <td>&lt; 1K (cold English prose essays &amp; technical memos)</td>
            <td class="num">880&ndash;1,870</td>
            <td class="num">0.08&ndash;0.12 s</td>
            <td class="num">14.9 ms</td>
            <td class="num"><strong>134.5</strong> (127.8 literary, 144.6 tech)</td>
            <td class="num">&lt; 0.02 GiB</td>
          </tr>
          <tr>
            <td>4K / 16K</td>
            <td class="num">3,652.9 / 3,440.8</td>
            <td class="num">1.12 s / 4.76 s</td>
            <td class="num">14.9&ndash;16.0 ms</td>
            <td class="num">211.5 / 214.5</td>
            <td class="num">0.04 / 0.16 GiB</td>
          </tr>
          <tr>
            <td>64K / 128K (3,942 prefill @ 137K)</td>
            <td class="num">3,701.6 / 3,679.2</td>
            <td class="num">17.70 s / 35.63 s</td>
            <td class="num">16.4&ndash;96.0 ms</td>
            <td class="num">218.1 (128K)</td>
            <td class="num">0.64 / 1.27 GiB</td>
          </tr>
          <tr>
            <td>256K / 512K</td>
            <td class="num">3,549.7 / 3,275.1</td>
            <td class="num">73.85 s / 160.08 s</td>
            <td class="num">66&ndash;120 ms</td>
            <td class="num">220.3 / 189.7</td>
            <td class="num">2.54 / 5.09 GiB</td>
          </tr>
          <tr class="highlight-row">
            <td>1M (999,646 tokens, addressing check)</td>
            <td class="num">2,803.8</td>
            <td class="num">356.54 s</td>
            <td class="num">116.9 ms</td>
            <td class="num">122.2 (174.0 warm)</td>
            <td class="num">10.18 GiB</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="table-wrap">
      <div class="table-caption"><strong>Table 7.</strong> Repository and full-file editing workload (high source overlap, <code>Dual-SAM v2.1</code> suffix verification at T = 0.60 0-TV, reported separately from cold synthesis).</div>
      <table class="booktabs">
        <thead>
          <tr>
            <th>Repository / File Context</th>
            <th class="num">Warm Prefix TTFT</th>
            <th class="num">Mean Accepted / Step</th>
            <th class="num">Post-TTFT Edit Decode</th>
            <th>Verification Regime</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>1.5K English policy document refactor (prose editing)</td>
            <td class="num">15.5 ms</td>
            <td class="num">36.4&ndash;49.8 tok/step</td>
            <td class="num"><strong>975&ndash;1,325 tok/s</strong></td>
            <td>Dirac point-mass 0-TV at <code>T = 0.60</code> (<code>M &le; 160</code>)</td>
          </tr>
          <tr>
            <td>2K&ndash;4K single-file C++/Python refactor</td>
            <td class="num">14.9 ms</td>
            <td class="num">55.8 tok/step</td>
            <td class="num"><strong>1,539.1 tok/s</strong></td>
            <td>Dirac point-mass 0-TV at <code>T = 0.60</code> (<code>M &le; 160</code>)</td>
          </tr>
          <tr>
            <td>16K multi-file C++20 repository edit</td>
            <td class="num">16.0 ms</td>
            <td class="num">82.4 tok/step</td>
            <td class="num"><strong>1,845.7 tok/s</strong></td>
            <td>Dirac point-mass 0-TV at <code>T = 0.60</code> (<code>M &le; 160</code>)</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="table-wrap">
      <div class="table-caption"><strong>Table 8.</strong> Multi-stream concurrency scaling from 1 to 64 simultaneous streams on one DGX Spark (cold synthesis, <code>Q4-DSpark-16</code>).</div>
      <table class="booktabs">
        <thead>
          <tr>
            <th>Metric</th>
            <th class="num">1</th>
            <th class="num">2</th>
            <th class="num">4</th>
            <th class="num">8</th>
            <th class="num">16</th>
            <th class="num">32</th>
            <th class="num">64 (3.25b)</th>
            <th class="num">64 (2.01b)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Aggregate decode (tok/s)</td>
            <td class="num">206&ndash;309</td>
            <td class="num">285.9</td>
            <td class="num">401.5</td>
            <td class="num">562.0</td>
            <td class="num">774.4</td>
            <td class="num">1,289.8</td>
            <td class="num"><strong>1,895.6</strong></td>
            <td class="num"><strong>2,416.9</strong></td>
          </tr>
          <tr>
            <td>E2E wall incl. prefill (tok/s)</td>
            <td class="num">191&ndash;299</td>
            <td class="num">271.1</td>
            <td class="num">372.6</td>
            <td class="num">505.9</td>
            <td class="num">670.9</td>
            <td class="num">1,047.5</td>
            <td class="num"><strong>1,433.7</strong></td>
            <td class="num"><strong>1,803.5</strong></td>
          </tr>
          <tr>
            <td>Per-stream active (tok/s)</td>
            <td class="num">214&ndash;309</td>
            <td class="num">145.7</td>
            <td class="num">106.3</td>
            <td class="num">73.5</td>
            <td class="num">50.5</td>
            <td class="num">41.6</td>
            <td class="num"><strong>29.1</strong></td>
            <td class="num"><strong>36.1</strong></td>
          </tr>
        </tbody>
      </table>
    </div>

    <p><strong>Zero-PyTorch IPC &amp; live OpenAI tool streaming.</strong> ALDRISE Engine communicates with a lightweight async Python SSE gateway over a binary Unix domain socket, streaming <code>delta.reasoning_content</code>, <code>delta.content</code>, and incremental XML-to-JSON <code>delta.tool_calls</code> chunks at 75&ndash;102 ms max inter-chunk latency—and releasing the GPU slot within <strong>111.5 ms</strong> when an HTTP client disconnects mid-generation.</p>

    <h2 id="sec-6">6. Optional gears and negative results</h2>
    <p>Three opt-in modes ship inside the unified ALDRISE Engine binary, kept off by default so their trade-offs remain explicit:</p>
    <ul>
      <li><strong><code>--loop-t3</code> (72-layer Looped-Qwen4 v2.2 thinking recurrence, credit <code>@jasontitus</code>):</strong> Loops middle layers 12&ndash;27 three times via pre-folded rank-128 bridges, raising competitive algorithms accuracy from 63.9% (23/36) to <strong>72.2% (26/36)</strong> at 130.0 tok/s when paired with 4.25-bpw NVFP4 MoE (30.85 GiB) and <code>enable_thinking=True</code>.</li>
      <li><strong><code>--track-b2</code> (2.01-bpw QAT-folded Shared-Expert LoRA):</strong> Folds rank-64 distilled Shared-Expert LoRAs into base weights ahead of quantization (0 runtime FLOPs, 21.53 GiB), reaching <code>PPL = 2.4448</code> (+0.0141 vs. FP8 teacher) and <strong>2,416.9 tok/s</strong> across 64 streams, while trading strict single-stream algorithmic accuracy (37.0%).</li>
      <li><strong><code>--tp 2</code> (Switchless Dual-Rail 200G ConnectX-7 RoCE v2 across 2&times; Sparks):</strong> Custom CUDA-graphed IBVerbs (12.25 &micro;s BF16 AllReduce, dynamically loaded via <code>dlopen</code> so TP=1 carries zero RDMA link dependency), reaching <strong>422.4 tok/s</strong> cold coding mean (531.2 peak) and <strong>4,863 tok/s</strong> 137K prefill in 18.65 GiB/Spark.</li>
    </ul>

    <div class="table-wrap">
      <div class="table-caption"><strong>Table 9.</strong> Optimizations tested and rejected during ALDRISE Engine V5.8.5 development.</div>
      <table class="booktabs">
        <thead>
          <tr>
            <th>Candidate Optimization</th>
            <th>Proxy Gate Passed</th>
            <th>Execution Failure Caught</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>3.0-bpw Hyper-Connections (<code>--hc-qtip</code>)</td>
            <td>137K needle &amp; canary checks 8/8 (+1.2 tok/s)</td>
            <td>Competitive algorithms collapsed 63.9% &rarr; 41.7% (&minus;22.2 pp)</td>
          </tr>
          <tr>
            <td><code>presence_penalty &gt; 0</code> inside <code>&lt;think&gt;</code></td>
            <td>Standard 0.5&ndash;1.5 sampling defaults</td>
            <td>Synonym-tangent loops dropped long frontend completions 100% &rarr; 60%</td>
          </tr>
          <tr>
            <td>Perplexity-only sign-off on 2-bit MoE</td>
            <td><code>PPL = 2.4448</code> (+0.0141 vs. FP8 teacher)</td>
            <td>Lost &minus;32 pp on tail-expert algorithmic C++20/Python synthesis</td>
          </tr>
          <tr>
            <td>INT8 RoCE wire collectives &amp; fixed <code>M = 12</code> trees</td>
            <td>+0.3% wire speed; wide draft capacity</td>
            <td>&minus;8.3 pp coding accuracy on INT8 wire; &minus;28.1 tok/s on low-conf prose</td>
          </tr>
        </tbody>
      </table>
    </div>

    <h2 id="sec-7">7. Reproduce with ALDRISE QuickGate, acknowledgments, and citation</h2>
    <pre><code>git clone https://github.com/Aldrise/aldrise-qwen4-spark.git &amp;&amp; cd aldrise-qwen4-spark
./scripts/setup_and_download.sh
./scripts/serve_tp1.sh
python3 eval/aldrise_quickgate.py --url http://127.0.0.1:8014 --quick</code></pre>

    <p><strong>Acknowledgments.</strong> We build upon <code>Qwen4-35B-A3B</code> by the Qwen Team (Apache-2.0), Tseng et al. (2024, <em>QTIP</em>), Chee et al. (2023, <em>QuIP</em> / LDLQ), Leviathan et al. (2023) &amp; Chen et al. (2023, <em>Speculative Decoding</em>), Saxena (2023) &amp; He et al. (2024, <em>PLD / REST</em>), Tang et al. (2024, <em>Quest</em>), DFlash / RadixArk block-diffusion drafting, and <code>@jasontitus</code> (<em>Looped-Qwen4 v2.2</em>).</p>

    <pre><code>@misc{aldrise2026spark,
  title  = {ALDRISE Engine V5.8.5: Breaking the 273 GB/s Wall for
             Qwen4-35B-A3B on One NVIDIA DGX Spark},
  author = {{ALDRISE}},
  year   = {2026},
  month  = dec,
  note   = {Technical report, ALDRISE Engine V5.8.5},
  url    = {https://aldrise.com/releases/v5-8-5/}
}</code></pre>
""".replace("{FIG1_SVG}", FIG1_SVG).replace("{FIG2_SVG}", FIG2_SVG)

# ---------------------------------------------------------------------------
# Page 4B: V5.9 Release & SparkModelBench Report (/releases/v5-9/)
# ---------------------------------------------------------------------------
REPORT_V59_BODY = r"""    <div class="eyebrow-date">Dec 10 &middot; ALDRISE Engine V5.9.2 Release &amp; Benchmark Report</div>
    <h1 class="article-title">ALDRISE Engine V5.9.2: #1 on SparkModelBench (96.7/100), 10,113 tok/s 32K Prefill, 226.7 ms NVMe Cold-Reboot Restore &amp; Native Anthropic API</h1>
    <p class="page-deck">Crossing 10,000+ tok/s 32K cold prefill on one NVIDIA DGX Spark (405.4 ms per 4,096-token chunk via disaggregated <code>PF128_MXF4</code> hardware block-scaled NVFP4 MoE), 226.7 ms 50K cold-reboot NVMe <code>.asnap</code> prefix state restore (220,406 effective tok/s, 28.1&times; faster across container restarts), a zero-proxy Anthropic <code>/v1/messages</code> SSE endpoint for Claude Code CLI, 2,030.1 tok/s 64-stream serving, +0.0071 32K &Delta;NLL, and a perfect 75.0 / 75.0 speed &amp; fidelity sweep on SparkModelBench.</p>

    <div class="article-meta-bar">
      <span><strong>ALDRISE Engine (V5.9.2):</strong> <a href="https://github.com/Aldrise/aldrise-qwen4-spark/tree/v5.9.2" target="_blank" rel="noopener">Aldrise/aldrise-qwen4-spark @ v5.9.2</a></span>
      <span><strong>Weights (30.5 GiB):</strong> <a href="https://huggingface.co/ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121" target="_blank" rel="noopener">Qwen4-35B-A3B-ALDRISE-SM121</a></span>
      <span><strong>Base Architecture:</strong> <a href="/releases/v5-8-5/">V5.8.5 Paper</a></span>
    </div>

    <h2>1. SparkModelBench 7-Lane Evaluation (`sparkmodelbench-v1`)</h2>
    <p>Evaluated from a cold boot in a single continuous server session on one headless NVIDIA DGX Spark (<code>GB10</code>, <code>sm_121a</code>, 128 GB unified LPDDR5x, <code>TP=1</code>, <code>--disagg-nvfp4-prefill --max-ctx 270336 --max-batch 8 --prefill-chunk 4096 --vl1-tau 0.08 --cpuset-cpus 5-9,15-19</code>, 45.80 GiB resident weights) against the unedited <a href="https://github.com/Enntity/sparkmodelbench" target="_blank" rel="noopener">Enntity / RigMark SparkModelBench</a> 7-lane suite (<code>cdb60ac1</code>, 28/28 verified <code>SHA256SUMS</code>), <strong>ALDRISE Engine V5.9.2</strong> achieves an overall <strong>SparkIndex of 96.7 / 100.0</strong>—taking <strong>#1</strong> overall ahead of every competing native CUDA/Rust and vLLM stack and earning the maximum possible <strong>75.0 / 75.0</strong> across all five serving throughput, long-context recall, and distribution fidelity pillars:</p>
    <ul>
      <li><strong>Distribution Fidelity &amp; 2-Hop Needles (20.0 / 20.0, <code>CALIBRATED</code>):</strong> <strong>24/24 (100%)</strong> deterministic 2-hop needles across 16K&ndash;128K depths in 182.30 s, and <strong>0.92476 overall NLL</strong> across 55,671 teacher-forced tokens in 17.92 s (1.32692 short mix, 0.61541 long 32K doc = <strong>+0.0071 32K &Delta;NLL</strong> vs. official BF16, 0 non-finite tokens).</li>
      <li><strong>Staggered C4 Agentic Arrival (20.0 / 20.0):</strong> <strong>16.48 s</strong> median measured wall time across four staggered ~16K-token field-guide streams (<strong>15.87 s</strong> best round, 0.53&ndash;0.56 s longest visible gap, 100% full streams).</li>
      <li><strong>Long-Context Cold Prefill &amp; Prefix Replay (15.0 / 15.0):</strong> <strong>9,685.8</strong> (8K), <strong>9,992.2</strong> (32K, <strong>10,013.1 peak</strong>; <strong>10,112.5 tok/s</strong> median / 10,121.7 peak in <code>B = 1</code> mode), <strong>9,923.8</strong> (65K, 9,944.1 peak), <strong>9,761.9</strong> (131K, 9,780.2 peak), and <strong>9,363.8 tok/s</strong> (262K, 9,374.4 peak) verified cold prefill (zero cached tokens reported on every first run), paired with <strong>0.025&ndash;0.085 s</strong> exact-prefix replay (<strong>1.20M&ndash;3.28M tok/s</strong> at 32K&ndash;65K; up to <strong>4.73M tok/s</strong> at 262K).</li>
      <li><strong>Single-Stream Decode (12.0 / 12.0, 15/15 gates):</strong> <strong>231.92 tok/s</strong> code, <strong>123.54 tok/s</strong> prose, and <strong>408.22 tok/s</strong> structured JSON (227.0 tok/s geometric mean at <code>T = 0.0</code>, <code>reasoning_effort = low</code>).</li>
      <li><strong>Barrier Concurrency (8.0 / 8.0):</strong> <strong>165.97</strong> (C1), <strong>211.00</strong> (C2), <strong>316.67</strong> (C4), and <strong>463.89 tok/s</strong> (C8, <strong>472.0 peak</strong>) aggregate end-to-end throughput including prefill and scheduling.</li>
      <li><strong>RigMark Quality (21.7 / 25.0):</strong> <strong>10/12</strong> executable multi-turn tasks passed (4/4 coding including both Go <code>gofmt</code> contracts) in 300.6 s total suite wall time.</li>
    </ul>

    <div class="table-wrap">
      <div class="table-caption"><strong>Table 1.</strong> Qwen4-35B-A3B single-Spark (<code>TP=1</code>) comparison scored directly by <code>leaderboard/build.py</code> against <code>sparkmodelbench @ cdb60ac1</code> (re-anchored family speed scores).</div>
      <table class="booktabs">
        <thead>
          <tr>
            <th>Engine (1&times; DGX Spark, TP=1)</th>
            <th class="num">SparkIndex</th>
            <th class="num">Quality</th>
            <th class="num">Needles</th>
            <th class="num">32K &Delta;NLL</th>
            <th class="num">Stag. C4</th>
            <th class="num">Code</th>
            <th class="num">Prose</th>
            <th class="num">Struct</th>
            <th class="num">Prefill 32K</th>
            <th class="num">Prefill 262K</th>
            <th class="num">C8 Agg</th>
          </tr>
        </thead>
        <tbody>
          <tr class="highlight-row">
            <td><strong>ALDRISE Engine V5.9.2</strong> (<code>CALIBRATED</code>)</td>
            <td class="num"><strong>96.7</strong></td>
            <td class="num">10/12</td>
            <td class="num"><strong>24/24</strong></td>
            <td class="num"><strong>+0.0071</strong></td>
            <td class="num"><strong>16.48 s</strong></td>
            <td class="num"><strong>231.9</strong></td>
            <td class="num"><strong>123.5</strong></td>
            <td class="num">408.2</td>
            <td class="num"><strong>9,992</strong></td>
            <td class="num"><strong>9,364</strong></td>
            <td class="num"><strong>463.9</strong></td>
          </tr>
          <tr>
            <td>Flux Engine v1.3.2 (<code>CALIBRATED</code>)</td>
            <td class="num">95.2</td>
            <td class="num">10/12</td>
            <td class="num">24/24</td>
            <td class="num">+0.0081</td>
            <td class="num">16.54 s</td>
            <td class="num">197.9</td>
            <td class="num">112.3</td>
            <td class="num"><strong>506.7</strong></td>
            <td class="num">9,173</td>
            <td class="num">7,998</td>
            <td class="num">438.7</td>
          </tr>
          <tr>
            <td>ALDRISE Engine V5.9 (QTIP-only, 28.86 GiB)</td>
            <td class="num">93.8</td>
            <td class="num">10/12</td>
            <td class="num">24/24</td>
            <td class="num">+0.0086</td>
            <td class="num">17.17 s</td>
            <td class="num">228.6</td>
            <td class="num">121.2</td>
            <td class="num">416.3</td>
            <td class="num">7,975</td>
            <td class="num">7,065</td>
            <td class="num">433.6</td>
          </tr>
          <tr>
            <td>vLLM + Lex4 v3 SM121a <code>mma_v16</code> (<code>CALIBRATED</code>)</td>
            <td class="num">87.6</td>
            <td class="num">10/12</td>
            <td class="num">24/24</td>
            <td class="num">+0.0040</td>
            <td class="num">18.56 s</td>
            <td class="num">162.8</td>
            <td class="num">97.6</td>
            <td class="num">277.4</td>
            <td class="num">7,088</td>
            <td class="num">6,184</td>
            <td class="num">406.1</td>
          </tr>
          <tr>
            <td>RAD v0.77.0 (<code>CALIBRATED</code>)</td>
            <td class="num">86.8</td>
            <td class="num">11/12</td>
            <td class="num">24/24</td>
            <td class="num">+0.0120</td>
            <td class="num">21.44 s</td>
            <td class="num">166.2</td>
            <td class="num">104.9</td>
            <td class="num">259.0</td>
            <td class="num">6,696</td>
            <td class="num">6,053</td>
            <td class="num">344.2</td>
          </tr>
        </tbody>
      </table>
    </div>

    <h2>2. Breaking 10,000 tok/s Prefill on GB10: Disaggregated `PF128_MXF4` + L2-Resident Subsystems (808.9 ms &rarr; 507 ms &rarr; 405.4 ms per 4,096 Tokens)</h2>
    <p>Cutting 40-layer <code>M = 4,096</code> prefill latency from 808.9 ms in V5.8.5 to 507 ms in compact QTIP-only V5.9 (28.86 GiB weights / 39.10 GiB @ 1M) and down to <strong>405.4 ms</strong> in disaggregated V5.9.2 (<strong>2.00&times; speedup</strong> over V5.8.5; <strong>10,112.5 tok/s</strong> median / 10,121.7 peak 32K cold prefill in <code>B = 1</code> mode, 3.240 s TTFT; <code>STACK:0</code> zero register spill across every kernel) combines phase-specialized hardware block-scaled NVFP4 MoE prefill with L2-resident dense, GDN, and QSA kernels:</p>
    <ul>
      <li><strong>Disaggregated <code>PF128_MXF4</code> Hardware Block-Scaled NVFP4 MoE Prefill (<code>--disagg-nvfp4-prefill</code>, 166.7 ms &rarr; 87.2 ms Stage 1+2 = 38,623 tok/s MoE-only):</strong> While 3.25-bpw Hadamard-64 QTIP minimizes memory traffic during bandwidth-bound decode and speculative verification, large-batch prefill (<code>M = 4,096</code>, ~32,768 active token-expert assignments per layer) becomes compute-bound on Viterbi shift-register trellis bit-unpacking. Adding an optional +16.94 GiB NVFP4 routed MoE sidecar (45.80 GiB resident weights, 56.04 GiB total at full 1M context—leaving ~71 GiB free on a 128 GB Spark) routes large prefill chunks (<code>M &ge; 3,072</code>) through custom <code>mma.sync.aligned.block_scale.m16n8k64.row.col.f32.e2m1.e2m1.f32.ue8m0</code> Blackwell Tensor-Core kernels with fast dynamic UE8M0 quantization, while keeping short multi-turn tool steps (<code>M &lt; 3,072</code>) and all decode/verification 100% phase-consistent on 3.25-bpw Hadamard-64 QTIP (+0.0071 32K &Delta;NLL). Without the sidecar, compact 28.86 GiB QTIP-only mode retains V5.9&rsquo;s 8-warp <code>PF64_8W</code> L2-resident prefill (~7,975 tok/s at 32K, 88.7% of GB10&rsquo;s physical LPDDR5x MoE weight-pin ceiling).</li>
      <li><strong>FP8 Tensor-Core 128-Channel Hyper-Connections &amp; Attention QKV/RoPE + Single-Wave 128-CTA <code>V32</code> WY GDN Scan:</strong> Large-chunk prefill (<code>M &ge; 2,048</code>) dispatches 81 Hyper-Connection <code>W_up</code> projections (103.5 ms &rarr; 80.7 ms) and QKV + fused RoPE prep on FP8 Tensor Cores alongside our single-wave 128-CTA <code>V32</code> Chunk-64 WY Gated DeltaNet scan (197.2 ms &rarr; 105.5 ms), vectorized 4-tap dilated PLE convolutions, and in-register Block-8/16 NVFP4 QSA scoring + 2-CTA/SM Union FP8 attention (120.6 ms &rarr; 49.6 ms).</li>
    </ul>

    <h2>3. 226.7 ms Cold-Reboot NVMe `.asnap` Prefix Persistence (`220,406 effective tok/s`, 28.1&times; Faster)</h2>
    <p>In hybrid linear-attention models, recurrent Gated DeltaNet states cannot be sliced or reconstructed without re-scanning every historical token—so restarting a container or rebooting a workstation normally forces a multi-second cold prefill on 50K&ndash;100K repository contexts. Passing <code>--snap-dir /path/to/nvme</code> persists synchronized <code>(30&times; FP32 GDN state + 10&times; FP8 KV + 10&times; NVFP4 QSA index)</code> checkpoints keyed by 64-bit FNV-1a token-prefix hash (549 MiB at 50K tokens). On a cold container restart, an 8-thread page-aligned <code>O_DIRECT</code> + <code>POSIX_FADV_WILLNEED</code> loader streams the <code>.asnap</code> state directly from GB10&rsquo;s NVMe SSD into unified LPDDR5x in <strong>226.7 ms</strong> at 50,000 tokens (<strong>220,406 effective tok/s</strong> vs. 6,367 ms cold prefill = <strong>28.1&times; speedup</strong>), producing <strong>100% bit-exact</strong> token-for-token continuations.</p>

    <h2>4. Native Anthropic `/v1/messages` API (Claude Code CLI), 2,030.1 tok/s 64-Stream Serving &amp; Decode Gains</h2>
    <p>All single-stream speculative verification paths preserve V5.8.5&rsquo;s 309.4 tok/s cold code generation, 134.5 tok/s cold English prose, and 1,539&ndash;1,847.4 tok/s repository edits, while adding three production serving upgrades:</p>
    <ul>
      <li><strong>Zero-Proxy Anthropic Messages API (<code>POST /v1/messages</code> &amp; <code>/v1/messages/count_tokens</code>):</strong> Point Claude Code CLI or Anthropic SDK agents directly at ALDRISE Engine (<code>ANTHROPIC_BASE_URL=http://127.0.0.1:8014 claude --model qwen4-35b-a3b</code>) with zero LiteLLM or translation proxy overhead. The async IPC gateway natively translates system blocks, tool schemas, and multi-turn <code>tool_result</code> histories into Qwen4&rsquo;s chat format and streams spec-compliant <code>thinking_delta</code>, <code>signature_delta</code>, <code>text_delta</code>, and incremental <code>tool_use</code> <code>input_json_delta</code> SSE events alongside OpenAI <code>/v1/chat/completions</code>, <code>/v1/completions</code> (exact FP64-accumulated BF16 <code>lm_head</code> prompt logprobs), and <code>/tokenize</code>.</li>
      <li><strong>2,030.1 tok/s 64-stream continuous batching (1,517.3 tok/s E2E wall) &amp; 463.9 tok/s C8:</strong> Combining <code>M_TILE = 16</code> multi-stream tail-drain scheduling, L2-resident <code>h_buf</code> transitions, and Variance-Gated L1 early-exit drafting (<code>--vl1-tau 0.08</code>, skipping Drafter Layer 1 when Layer 0 top-1/top-2 margin &ge; 0.08) lifts <code>C8</code> barrier throughput to <strong>463.89 tok/s</strong> (472.0 peak) and 64-stream serving to <strong>2,030.1 tok/s</strong> aggregate decode on the compact 28.86 GiB QTIP stack.</li>
      <li><strong>+11.4% faster greedy <code>T = 0.0</code> decode (147.6 &rarr; 164.4 tok/s):</strong> Confidence-adaptive deterministic <code>Det4</code> verification trims greedy verification steps without altering deterministic argmax token trajectories.</li>
    </ul>
"""

# ---------------------------------------------------------------------------
# Page 4C: V8.0 Systems and Architecture Paper (/releases/v8-0/)
# ---------------------------------------------------------------------------
V80_REPRO = f"""    <p>Use a GB10 DGX Spark with 128 GB of unified memory, CUDA 13, GNU Make and a C++17 compiler. Serving also requires Docker, NVIDIA Container Toolkit and a local runtime image with Qwen4 support. The reference image is <code>vllm/vllm-openai:qwen4</code>.</p>

    <h3>Build the engine and verify the weights</h3>
    <p>Check out the release tag before building. The setup script downloads the <a href="https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4/tree/7d83fac3c8f038eebf69d6373e332853fb5001a7">pinned RadixArk checkpoint</a> and the <a href="{V80_WEIGHTS}">ALDRISE sidecars</a>. The manifest covers the full set of 40 sidecars. For a smaller installation, follow the <a href="{V80_FILES}/scripts/download_v8_sidecars.md">sidecar download guide</a> and use the corresponding offline check.</p>
    <pre><code>git clone https://github.com/Aldrise/aldrise-qwen4-spark.git
cd aldrise-qwen4-spark
git checkout --detach v8.0.1
make -j4
make -j4 precision
./scripts/setup_and_download.sh</code></pre>

    <p>From the repository root, check the full download against <a href="{V80_FILES}/SHA256SUMS.sidecars"><code>SHA256SUMS.sidecars</code></a>. The launcher&rsquo;s <code>--check</code> mode validates local inputs without starting a service.</p>
    <pre><code>manifest="$PWD/SHA256SUMS.sidecars"
(cd "${{QUANT_CAL:-$HOME/.cache/aldrise/v8/quant_cal}}" &amp;&amp; sha256sum -c "$manifest")
./scripts/start_aldrise_v8.sh --check
./scripts/start_aldrise_v8.sh --mode precision --check</code></pre>

    <h3>Start the server and run QuickGate</h3>
    <p>For the default Wave 22 build, run the following command. To test MIP-1, set <code>MOE_VARIANT=mip1</code> for both the offline check and the launch.</p>
    <pre><code>./scripts/start_aldrise_v8.sh</code></pre>
    <p>For RC20, stop the current engine and HTTP frontend before starting the other build.</p>
    <pre><code>./scripts/start_aldrise_v8.sh --mode precision</code></pre>
    <p>Run the client in a separate terminal on an isolated test system. Gate 7 executes generated code. Reserve memory for the 1M request and record warnings as well as failures.</p>
    <pre><code>python3 eval/aldrise_quickgate.py --url http://127.0.0.1:8014 --ctx-max 1000000</code></pre>"""

REPORT_V80_BODY = r"""    <div class="eyebrow-date"><time datetime="2026-12-14">14 December 2026</time> &middot; ALDRISE Engine Technical Report</div>
    <h1 class="article-title">{V80_TITLE}</h1>
    <p class="page-deck">How a single GB10 reads a repository, proposes several continuations at once and checks which tokens it can commit. We measure each stage separately and follow a coding agent across 61 turns.</p>

    <div class="article-meta-bar">
      <span><strong>ALDRISE</strong> &middot; Systems and architecture</span>
      <span><a href="{V80_SOURCE}">Aldrise/aldrise-qwen4-spark @ v8.0.1</a></span>
      <span><a href="{V80_WEIGHTS}">ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121</a></span>
    </div>

    <div class="toc-box">
      <div class="toc-title">Contents</div>
      <ol>
        <li><a href="#sec-1">Abstract and operating modes</a></li>
        <li><a href="#sec-2">Cold prefill on sm_121a</a></li>
        <li><a href="#sec-3">Specialist drafters and Spancast</a></li>
        <li><a href="#sec-4">Quantization, routing and LM-head verification</a></li>
        <li><a href="#sec-5">Multimodal agents and reproducibility</a></li>
      </ol>
    </div>

    <h2 id="sec-1">1. Abstract and operating modes</h2>
    <p><strong>Abstract.</strong> Reading 65,536 tokens and generating the next ten place different demands on a memory system. A large prompt supplies enough work to reuse each expert matrix across hundreds of rows. At decode time, the cost of fetching a matrix can dominate the work of applying it. We keep two representations of the routed experts on one NVIDIA DGX Spark. A block-scaled NVFP4 path handles large mixture-of-experts (MoE) prefills. A compressed decoder verifies a tree of proposals from a resident pool of specialists. The two paths share a request&rsquo;s recurrent and attention state.</p>
    <p>On Qwen4-35B-A3B, the <code>precision</code> mode reaches <strong>15,373 tok/s</strong> at 64K, passes 11 of 12 executable quality tasks and recovers all four long-context needles at 1,015,527 tokens. The default <code>standard</code> mode reaches <strong>284.97 tok/s</strong> on single-stream RigMark code and <strong>498.29 tok/s</strong> across eight streams. It passes 9 of 12 quality tasks. Two multi-turn tasks exhaust the output budget under <code>standard</code> and pass under <code>precision</code>.</p>

    <h3>1.1 Experimental design</h3>
    <p>Each V8.0 mode ran all seven lanes of <a href="https://github.com/Enntity/sparkmodelbench/tree/5f2ec1a830e63840f5a6c13a5fa0977f0d64f097">SparkModelBench</a> on one GB10 (<code>sm_121a</code>, TP=1), followed by the 1M QuickGate suite without a server restart. Both used up to eight slots and a 1,048,576-token context limit. Certification here records the checks each configuration passed and missed. The <a href="/releases/v5-9/">V5.9.2 archive</a> reports the earlier suite revision <code>cdb60ac1</code>.</p>
    <ul>
      <li><strong>Standard (default) &middot; Wave 22.</strong> OSAQ-295 experts, K7 dense decode, FP8 key/value (KV) cache, draft depth 10 and a single cut from 20 to 10 tree rows. The seven-lane trial used the default expert pair.</li>
      <li><strong>Precision (<code>--mode precision</code>) &middot; RC20.</strong> OSAQ-10 experts, Top-12 routing for short prompts and verification, Top-8 for large prefills, a 24 &rarr; 14 &rarr; 10 tree and a BF16 cache with an FP8 sparse-attention copy. The measured run used the original RC20 frontend. The release pairs both engine builds with the Wave 22 frontend.</li>
    </ul>

    <div class="table-wrap">
      <div class="table-caption" id="profiles"><strong>Table 1.</strong> Single-Spark results by release and operating mode. Throughput is in tok/s. Cold rows through 262K give the median of three zero-hit requests. The 1M row is a single QuickGate prompt. A dash indicates no corresponding archived measurement.</div>
      <table class="booktabs" aria-labelledby="profiles">
        <thead>
          <tr><th scope="col">Workload</th><th scope="col" class="num">V5.9.2</th><th scope="col" class="num">V8.0 standard</th><th scope="col" class="num">V8.0 precision</th></tr>
        </thead>
        <tbody>
          <tr><td>Cold prefill &middot; 8K (8,192)</td><td class="num">9,685.8</td><td class="num">14,012</td><td class="num">15,154</td></tr>
          <tr><td>Cold prefill &middot; 32K (32,768)</td><td class="num">9,992.2</td><td class="num">15,046</td><td class="num">15,362</td></tr>
          <tr class="highlight-row"><td>Cold prefill &middot; 64K (65,536)</td><td class="num">9,923.8</td><td class="num">15,243</td><td class="num">15,373</td></tr>
          <tr><td>Cold prefill &middot; 128K (131,072)</td><td class="num">9,761.9</td><td class="num">15,041</td><td class="num">15,155</td></tr>
          <tr><td>Cold prefill &middot; 262K (262,144)</td><td class="num">9,363.8</td><td class="num">14,608</td><td class="num">13,854</td></tr>
          <tr><td>Cold prefill &middot; 1M (1,015,527)</td><td class="num">&mdash;</td><td class="num">11,396</td><td class="num">10,479</td></tr>
          <tr><td>1M time to first token</td><td class="num">&mdash;</td><td class="num">89.12 s</td><td class="num">96.914 s</td></tr>
          <tr class="highlight-row"><td>RigMark code &middot; one stream</td><td class="num">231.92</td><td class="num">284.97</td><td class="num">210.73</td></tr>
          <tr><td>RigMark prose</td><td class="num">123.54</td><td class="num">158.33</td><td class="num">106.01</td></tr>
          <tr><td>RigMark structured output</td><td class="num">408.22</td><td class="num">455.33</td><td class="num">340.10</td></tr>
          <tr><td>Decode completion checks</td><td class="num">15/15</td><td class="num">14/15</td><td class="num">15/15</td></tr>
          <tr><td>Staggered C4 &middot; median wall time</td><td class="num">16.48 s</td><td class="num">11.587 s</td><td class="num">13.44 s</td></tr>
          <tr><td>Eight streams &middot; aggregate</td><td class="num">463.89</td><td class="num">498.29</td><td class="num">337.37</td></tr>
          <tr><td>Two-hop needles</td><td class="num">24/24</td><td class="num">24/24</td><td class="num">24/24</td></tr>
          <tr><td>Mean NLL &middot; <code>long_32k</code> &darr;</td><td class="num">0.61541</td><td class="num">0.621354</td><td class="num">0.618869</td></tr>
          <tr class="highlight-row"><td>SparkModelBench quality</td><td class="num">10/12</td><td class="num">9/12</td><td class="num">11/12</td></tr>
          <tr><td>1M QuickGate</td><td class="num">&mdash;</td><td class="num">7/8, 1 WARN</td><td class="num">8/8, 0 WARN</td></tr>
          <tr><td>SparkIndex &middot; respective snapshots</td><td class="num">96.7</td><td class="num">92.6</td><td class="num">91.1</td></tr>
        </tbody>
      </table>
    </div>

    <p><strong>Timing.</strong> For a prompt of \(N\) tokens with zero cache hits we report \(N/t_{\mathrm{first}}\), where \(t_{\mathrm{first}}\) is time to first token (TTFT) from request submission. Decode throughput counts the remaining \(L-1\) output tokens over the interval from the first token to the last. The eight-stream rate measures aggregate completions against a common wall clock. The four staggered arrivals exercise a different scheduler workload.</p>
    <p><strong>Comparison with V5.9.2.</strong> At 32K, RC20 reduces median TTFT from approximately 3.28 s to 2.133 s in the seven-lane suite. The corresponding increase in cold throughput is 53.7%. Against the separate V5.9.2 batch-one result of 10,112.5 tok/s, the increase is 51.9%. We use the seven-lane medians for the other release comparisons.</p>
    <p><strong>Fidelity and completion.</strong> The long document contributes 31,466 scored positions. The Wave 22 ordered-prefill diagnostic and the scored <code>standard</code> run span <strong>0.6169–0.6214</strong> mean negative log-likelihood (NLL). Only the latter contributes to Table 1, and it exceeded the 0.621 screening threshold. RC20 returned <strong>0.6189</strong> on repeated cold evaluations. One Wave 22 code reply reached 8,192 tokens, and the Python interval-merge canary produced the QuickGate warning. RC20 cleared those checks but missed its 260 tok/s code target. Each mode optimizes a distinct point on the speed–precision frontier.</p>
    <p><strong>Rankings on 14 December 2026.</strong> In separate local SparkIndex previews against the pinned reference set, <code>standard</code> scored <strong>92.6</strong> (#1 of 41 Qwen4-35B-A3B entries, #2 of 74 TP=1 systems) and <code>precision</code> scored <strong>91.1</strong> (#1 of 41 in the family, #3 of 74 at TP=1). Each preview added one candidate to the reference set. The default standard mode is published on SparkModelBench (PR #93) at 92.6 (#1 on Qwen4-35B-A3B). The older score of 96.7 used different reference anchors.</p>

    <h3>1.2 Cold synthesis, edits and live conversations</h3>
    <p>RigMark measures median decode over five cold requests per workload. Mega81 measures the arithmetic mean over tasks. A file edit can copy long stretches of the prompt. We keep these rates separate because an average across them would depend chiefly on the mix of requests.</p>

    <div class="table-wrap">
      <div class="table-caption" id="breakouts"><strong>Table 2.</strong> Additional single-stream measurements. Ranges connect different experiments and are not confidence intervals. The V5.9.2 column gives the closest available reference.</div>
      <table class="booktabs" aria-labelledby="breakouts">
        <thead>
          <tr><th scope="col">Workload</th><th scope="col">Scope</th><th scope="col" class="num">V5.9.2</th><th scope="col" class="num">V8.0 experiments</th></tr>
        </thead>
        <tbody>
          <tr><td>C++20, tok/s</td><td>MIP-1 Mega81 means. The final run reproduced 320.80. The earlier 321.6 run matched 35 of 37 task outputs on replay.</td><td class="num">327.2</td><td class="num">320.80–321.6</td></tr>
          <tr><td>Prose, tok/s</td><td>Wave 22 and the earlier Wave 21 Hot32K run. The scored gain is 28.2% over V5.9.2 and about +36% over RC16 (116.57).</td><td class="num">123.54</td><td class="num">158.33–158.88</td></tr>
          <tr><td>Structured, tok/s</td><td>OSAQ-295 in the seven-lane run and MIP-1 in the separate decode suite.</td><td class="num">408.22</td><td class="num">455.33–470.72</td></tr>
          <tr><td>4K edits, tok/s</td><td>Selected Wave 22 and Wave 19 trials with 4,096 output tokens. The archive reports a 2K–4K file refactor.</td><td class="num">1,539.1</td><td class="num">2,001.6–2,238.5</td></tr>
          <tr><td>Agent decode, tok/s</td><td>At 140K–154K in a 61-turn session reaching 155K context.</td><td class="num">&mdash;</td><td class="num">263–290</td></tr>
          <tr><td>Warm TTFT</td><td>Follow-up turns with prefix reuse. A separate 1280 &times; 720 image took 197.9 ms to encode on <code>cuda:0</code>.</td><td class="num">&mdash;</td><td class="num">39.7–42.2 ms</td></tr>
        </tbody>
      </table>
    </div>

    <p>The final MIP-1 experiment passed 26/37 cold tasks, including 13/18 C++20 tasks. Its C++20 rate was 308.24 tok/s when pooling tokens and seconds, with a 372.13 tok/s peak. The <strong>401.3 tok/s</strong> peak came from a different, earlier OSAQ linear verifier. The 2,001.6 tok/s edit also changed on replay. Final matched edit runs measured 1,510.10–1,560.41 tok/s, and the <code>standard</code> QuickGate edit reached 1,881.7 tok/s.</p>

    <figure class="paper-fig">
      <a href="/assets/v80-comparison.png"><img src="/assets/v80-comparison.png" width="1600" height="900" loading="lazy" alt="Development runs comparing V5.9.2 and V8.0 on cold prefill, generation, edits and long conversations. Tables 1 and 2 separate the measured profiles and workloads."></a>
      <figcaption><strong>Figure 1.</strong> Development measurements across builds. The graphic uses the V5.9.2 batch-one 32K result (10,113 tok/s), an approximate 1M baseline of 6,676 tok/s, the earlier RC19 1M run (10,946 tok/s) and selected decode peaks. Use Table 1 for the final profile comparisons. The graphic&rsquo;s strict 0-TV label overstates what the tests establish. <a href="#sec-4">Section 4</a> identifies a counterexample to whole-sequence agreement.</figcaption>
    </figure>

    <h2 id="sec-2">2. Breaking the 15,000 tok/s cold prefill wall on <code>sm_121a</code></h2>
    <p>The Spark has 128 GB of unified LPDDR5x with 273 GB/s peak bandwidth. We can afford a second layout of the routed weights if it saves work each time we read a prompt. Here <em>disaggregated</em> means that prefill and decode use separate weight formats on the same device. The request stays on that device throughout.</p>

    <h3>2.1 An 8,192-row CUDA graph</h3>
    <p>Suppose \(M\) prompt rows each select \(k\) of \(E=256\) experts at a layer. If \(n_e\) counts assignments to expert \(e\), then the mean number of rows available to each expert is</p>
    <div class="math-block">
      $$\bar n=\frac{1}{E}\sum_{e=1}^{E} n_e=\frac{Mk}{E}.
        \qquad k=8:\quad 4{,}096\mapsto128,\quad 8{,}192\mapsto256.$$
    </div>
    <p>Doubling the <a href="/releases/v5-9/">V5.9.2</a> chunk size doubles the mean reuse of an expert matrix. Actual loads are skewed. Grouping rows by expert lets the <code>PF128_MXF4</code> kernel process full tiles where the load permits. For large chunks, a captured macro graph with \(M=8{,}192\) sends the gate, up and down projections through block-scaled NVFP4 Tensor Cores. The instruction <code>mma.sync.aligned.block_scale.m16n8k64.row.col.f32.e2m1.e2m1.f32.ue8m0</code> multiplies E2M1 tiles with UE8M0 scales and accumulates into FP32. The shared expert gate folds into the reduction, preserving the BF16 rounding point.</p>
    <p>For short tool replies there are too few rows to amortize this setup. The <code>standard</code> engine uses <code>--qtip-short-prefill</code> to keep eligible short projections on the K7 decode path. Large chunks use FP8 dense kernels with selective acceleration of interior projections. The profiled configuration excludes the first and last 14 layers from that selective substitution. The dispatch decision uses the uncached suffix, so a ten-token follow-up to a 100K prompt can take the short path.</p>

    <h3>2.2 Recurrent state and the 24 MiB L2 cache</h3>
    <p>Thirty of the forty layers use Gated DeltaNet (GDN). For a fixed input sequence, write the update of one head as \(S_i=A_i S_{i-1}+B_i\). Each pair composes with its predecessor in order. For a block that ends at \(b\), the map from the incoming state has the form</p>
    <div class="math-block">
      $$S_b=(A_b\cdots A_1)S_0+\sum_{i=1}^{b}(A_b\cdots A_{i+1})B_i,\qquad b=64.$$
    </div>
    <p>The empty product is the identity. A single-wave Chunk-64 TreeWY scan uses a compact WY representation of the low-rank updates. It computes the within-block contributions in parallel, passing the FP32 state across block boundaries. During tree verification each node inherits only its ancestors&rsquo; updates. Only the accepted branch advances the persistent state.</p>
    <p>Four residual streams at width 2,048 occupy 64 MiB for 8,192 rows even at one byte per element. The full intermediate would overflow GB10&rsquo;s 24 MiB L2. The Hyper-Connection ring recycles smaller tiles as the next projection consumes them. This decouples the number of live activation rows from the number of token assignments grouped for a large MoE multiply.</p>

    <h3>2.3 Sparse attention and the long-context crossover</h3>
    <p>The other ten layers use grouped-query attention. An NVFP4 QSA page-summary index costs <strong>180 MiB</strong> at 1,048,576 tokens. For each group of 16 queries, Union-16 forms \(\mathcal U=\bigcup_{i=1}^{16}\mathcal P_i\) from their selected page sets. An FP8 <code>m16n8k32</code> kernel can read a shared tile once. Each row retains its own page-selection and causal masks. As the selected sets diverge, the union grows and the benefit of shared loads declines.</p>
    <p>The profiles cross between 128K and 262K. RC20 keeps BF16 KV as the authoritative state and a temporary E4M3 copy for sparse attention on full blocks. A slot change or restore invalidates that copy. At full capacity it adds 10 GiB of scratch. The RC20 1M run used swap and skipped a host archive larger than the 12 GiB budget. These observations motivate reserving memory headroom. The experiment cannot isolate the copy&rsquo;s contribution to the slowdown.</p>

    <div class="table-wrap">
      <div class="table-caption" id="latency"><strong>Table 3.</strong> Time to first token from the cold runs in Table 1 and immediate exact-prefix replay on Wave 22. The first request had zero hits at every length. Replay hit every prompt token.</div>
      <table class="booktabs" aria-labelledby="latency">
        <thead>
          <tr><th scope="col">Prompt</th><th scope="col" class="num">Standard, cold</th><th scope="col" class="num">Precision, cold</th><th scope="col" class="num">Standard, replay</th></tr>
        </thead>
        <tbody>
          <tr><td>8K</td><td class="num">0.585 s</td><td class="num">0.541 s</td><td class="num">3 ms</td></tr>
          <tr><td>32K</td><td class="num">2.178 s</td><td class="num">2.133 s</td><td class="num">4 ms</td></tr>
          <tr class="highlight-row"><td>64K</td><td class="num">4.299 s</td><td class="num">4.263 s</td><td class="num">7 ms</td></tr>
          <tr><td>128K</td><td class="num">8.714 s</td><td class="num">8.649 s</td><td class="num">10 ms</td></tr>
          <tr><td>262K</td><td class="num">17.946 s</td><td class="num">18.921 s</td><td class="num">18 ms</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="sec-3">3. Resident multi-specialist drafter pool and the 3.1 MiB Spancast Product-of-Experts</h2>
    <p>A coding agent may explain a bug, produce a patch, emit JSON and resume a Go implementation in the same conversation. A single generic drafter can underfit the different syntax and vocabulary of those tasks. A poor guess near the root makes every descendant of that guess useless. The quantity that matters is the number of tokens the target commits per unit of wall time.</p>

    <h3>3.1 Four resident specialists and five routing labels</h3>
    <p>The engine keeps <strong>4&times; DSpark-24</strong> specialists resident. Each uses a 3-bit Hadamard-32 backbone and a 98,304-entry draft vocabulary. DSpark-24 provides a block of 24 positions, one anchor and 23 forecasts. The five-layer backbone processes the masked positions in parallel. At depth \(D=10\) only \(D+1\) rows are active.</p>
    <p>The router distinguishes <code>cpp</code>, <code>web</code>, <code>py</code>, <code>prose</code> and <code>go</code>. Web and Python share a slot. The specialists share a WideEngram-56 table and a PHOTON R-pinned KV ring. Compatible context projections let the engine retain committed context across a change of specialist. Each additional specialist costs about <strong>381 MiB</strong>. Switching resident weights incurs <strong>0 ms</strong> of loading latency. The router still has to score the request.</p>
    <p>Recent conversation tokens supply the routing evidence, with extra weight on the latest user message. The router excludes the initial system block on long conversations. The target still receives the entire prompt. In a test with an 11,042-token system prompt mentioning Go, both web turns selected the web specialist. An isolated occurrence of &ldquo;golang&rdquo; could still fall back to C++. During packed decoding the batch shares an active specialist. Single-stream execution restores the selection for that conversation.</p>

    <h3>3.2 A cooperative SRAM rollout in 0.34 ms</h3>
    <p>The parallel forecast sees the same anchor at every future position. Spancast adds a recurrent prediction conditioned on the particular path a branch has taken. Its TC3 proposer has a <strong>3.1 MiB</strong> working set that fits in L2/SRAM. Cooperating blocks keep compressed tiles close to the computation while updating the branch states. At \(D=10\), the <strong>0.34 ms</strong> figure measures the cooperative rollout alone. The full draft also pays for DSpark, candidate extraction and tree selection.</p>
    <p>For a parent history \(h\) at depth \(d\), let \(U_d\) denote the parallel unary logit, \(R_d\) the recurrent readout and \(M_d\) the history-dependent Markov correction. On their common shortlist \(\mathcal C_d\), the log-linear Product-of-Experts (PoE) uses depth-specific weights and temperature \(\tau\).</p>
    <div class="math-block">
      $$s_d(v\mid h)=\frac{\lambda_d U_d(v)+(1-\lambda_d)R_d(v\mid h)+\gamma_d M_d(v\mid h)}{\tau}$$
      $$q_d(v\mid h)=\frac{\exp s_d(v\mid h)}{\sum_{u\in\mathcal C_d}\exp s_d(u\mid h)}.$$
    </div>
    <p>Adding logits multiplies the corresponding exponentiated scores. Normalizing once over the shared support cancels parent-specific constants. The two branches start from the same seed, so \(\lambda_1=1\). The Markov term enters once. The selector merges identical paths and retains every ancestor needed to verify a selected node. A token missing from the shortlist can still be emitted by the target.</p>

    <h3>3.3 Prune once and measure the cost per committed token</h3>
    <p>Wave 22 uses an all-phase <strong>20 &rarr; 10</strong> tree for ordinary single-stream verification. It retains 20 rows through layer 13, then makes one mid-target cut and remaps the survivors for the remaining 27 layers. This costs \(13\cdot20+27\cdot10=530\) layer-rows against 800 for a full-width pass. This reduces the number of layer-rows by 33.75%. Expert traffic, synchronization and partially filled tiles determine the actual time saved.</p>

    <div class="table-wrap">
      <div class="table-caption" id="depth"><strong>Table 4.</strong> Depth sweep on one 1,024-token greedy control with the same output at each depth. Grouped OSAQ-295, Hot32K, width 20 &rarr; 10. Component timings came from companion profiled requests.</div>
      <table class="booktabs" aria-labelledby="depth">
        <thead>
          <tr><th scope="col">Depth</th><th class="num" scope="col">Draft</th><th class="num" scope="col">Target</th><th class="num" scope="col">LM head</th><th class="num" scope="col">Wall / step</th><th class="num" scope="col">Decode</th></tr>
        </thead>
        <tbody>
          <tr><td>23</td><td class="num">1.798 ms</td><td class="num">17.320 ms</td><td class="num">0.558 ms</td><td class="num">19.792 ms</td><td class="num">243.81 tok/s</td></tr>
          <tr><td>16</td><td class="num">1.695 ms</td><td class="num">17.309 ms</td><td class="num">0.557 ms</td><td class="num">19.602 ms</td><td class="num">246.17 tok/s</td></tr>
          <tr class="highlight-row"><td>10</td><td class="num">1.608 ms</td><td class="num">17.281 ms</td><td class="num">0.563 ms</td><td class="num">19.488 ms</td><td class="num">247.61 tok/s</td></tr>
        </tbody>
      </table>
    </div>

    <p>Reducing depth saved 0.190 ms of draft work and 0.304 ms of wall time per step. Widening the tree had a different outcome. Across pooled Hot32K code requests, Wave 21 produced 5.340 timed tokens per step in 19.926 ms. Wave 22 produced 5.717 in 21.898 ms. The extra accepted tokens failed to pay for the extra work, and the pooled rate fell from 267.97 to 261.07 tok/s.</p>

    <h3>3.4 Reuse in templates and source files</h3>
    <p>The clean <strong>Slot-SAM v4</strong> index supplies 6.5M events (6,515,528) from 2,991 files. It complements matches in the current request. A template may suggest a common code skeleton, but a long literal copy needs stronger evidence. <strong>Dual-SAM v2</strong> first checks a candidate continuation against the prompt. After confirmation it can offer a span as wide as \(M=160\). The target verifies that span, and a mismatch ends the copy.</p>
    <p>The final 4K replays each invoked the 160-row path 25 times. None of those invocations emitted four or fewer tokens. In contrast, a cold function with no matching source has to rely on short neural proposals. This is why edit speed is a poor predictor of cold synthesis speed.</p>

    <h2 id="sec-4">4. Output-Space Activation Quantization, energy-preserving Top-12 routing and the certified Rank-32 PCA LM head</h2>

    <h3>4.1 Calibrating the routed experts</h3>
    <p>A coefficient error matters most when a frequently occurring input points along that error. Output-Space Activation Quantization (OSAQ) uses calibration activations to assess the effect of a compressed matrix on its outputs. For a matrix \(W\), approximation \(\widehat W\) and activation columns \(X\), the local squared-error criterion can be written as</p>
    <div class="math-block">
      $$\mathcal L_{\mathrm{out}}=\frac{1}{n}\left\|(W-\widehat W)X\right\|_F^2
      =\operatorname{tr}\!\left[(W-\widehat W)\frac{XX^\top}{n}(W-\widehat W)^\top\right].$$
    </div>
    <p>The second moment of the activations weights the error by the directions seen in the calibration set. Hadamard-64 rotation spreads outlier channels before QTIP trellis coding. The gate and up matrices together contain twice as many coefficients as the down projection. Spending a bit on the latter costs less, and the choice of precision can vary across layers and experts.</p>
    <ul>
      <li><strong>OSAQ-295</strong> is the nominal 2.96-bpw indexed pair in <code>standard</code>. Its routed payload averages 2.896566 bits per weight when counting row scales and excluding headers, indices and shared weights.</li>
      <li><strong>MIP-1</strong> is the alternate 2.66-bpw pair. On the same accounting basis it uses 2.665625 bits per weight. It achieved the fastest final C++20 mean in Table 2 and missed the Go formatting check during screening.</li>
      <li><strong>OSAQ-10</strong> is the <code>precision</code> pair. It uses K5/K6 trellises for the combined gate and up projections and K6/K7 for the down projection. This preserves higher precision in the projection that writes back to the residual stream.</li>
    </ul>
    <p>The ordered 32K diagnostic used NVFP4 prefill in every layer and gave the same 0.616918720 NLL with OSAQ-295 and MIP-1 installed. Neither decode sidecar processed a row in that test. The equality tells us about the shared prefill path. Executable generation tests exercise the compressed experts directly.</p>

    <h3>4.2 Preserving the leading expert weights</h3>
    <p>For token \(t\), sort the 256 router probabilities \(p_{t,i}\) in descending order and write \(S_{t,k}=\sum_{i=1}^k p_{t,i}\). Renormalizing twelve experts to unit mass would shrink the contribution of each of the original eight. RC20 applies the residual-energy scaling rule from EMNLP Eq. 4 on short prompts and verification steps.</p>
    <div class="math-block">
      $$\alpha_t=\frac{S_{t,12}}{S_{t,8}},\qquad
        y_t=\alpha_t\sum_{i=1}^{12}\frac{p_{t,i}}{S_{t,12}}E_i(x_t)
        =\sum_{i=1}^{12}\frac{p_{t,i}}{S_{t,8}}E_i(x_t).$$
    </div>
    <p>The original eight coefficients stay fixed. The next four add a residual correction. This preserves the original contribution algebraically, without asserting that the norm of the sum stays constant. Large direct prefills retain Top-8. A trial that switched to eight experts when their probability mass exceeded 0.72 did so on only 378 of 5,681,156 logged rows. That saved 0.00222% of expert assignments, too little to explain a material gain in throughput.</p>
    <p><strong>Where the quality score changed.</strong> Long chains of reasoning can loop until the output budget expires. Under <code>speed</code>, the Go transfer ledger and <code>statement-redact</code> exhausted that budget. Both completed with RC20, eliminating those observed stalls and raising the score from <strong>9/12 to 11/12</strong>. The redaction task passed <strong>21/21</strong> checks across three cases. Both Go tasks passed the public tests, regression tests and <code>gofmt</code>. Both modes missed the refusal check on the remaining boundary task. The modes also differ in weights, tree width and KV precision, so this comparison cannot attribute both recoveries to routing alone.</p>

    <h3>4.3 A fast shortlist and a certified Top-K search</h3>
    <p>Scoring every vocabulary entry requires reading 248,320 rows of width 2,048. The BF16 matrix alone occupies 1,017,118,720 bytes. The engine offers two ways to reduce traffic. Their guarantees differ.</p>
    <p><strong>1-bit + Hot-32K.</strong> A sign sketch nominates candidates, and a 32,768-entry hot vocabulary with pinned and aligned rows brings the resident bank to 33,152 entries. The second stage refines the shortlist with BF16 weights. This greedy path takes about <strong>0.55 ms</strong> per ordinary step in the depth sweep. The shortlist can miss the true winner. The audit below tests for that error.</p>
    <p><strong>NVFP4 + Rank-32 orthogonal PCA.</strong> The certified path starts with a compressed row \(\widetilde w_v\) and corrects the projection of its residual onto 32 orthonormal principal directions \(U\). For a hidden vector \(h\), define the corrected row and the remaining error radius by</p>
    <div class="math-block">
      $$\widehat w_v=\widetilde w_v+UU^\top(w_v-\widetilde w_v),\qquad
        \rho_v=\|w_v-\widehat w_v\|_2,\qquad U^\top U=I_{32}.$$
    </div>
    <p>By Cauchy&ndash;Schwarz, the unmodeled component can move the score by at most \(\rho_v\|h\|_2\) in real arithmetic. The implementation computes radii for the stored approximation and adds outward-rounded guards \(\epsilon_v\) for activation quantization and floating-point error. Let \(b_K\) be the K-th largest exact score among the candidates already evaluated. It is a lower bound on the full vocabulary&rsquo;s K-th score. A row is safe to discard only if</p>
    <div class="math-block">
      $$\widehat w_v^\top h+\rho_v\|h\|_2+\epsilon_v \lt b_K.$$
    </div>
    <p>Close candidates receive a tighter residual bound and then exact BF16 refinement as needed. Equality survives the test so the final comparison can break ties by token ID. If a bound cannot certify a decision, the verifier can fall back to a full projection.</p>

    <div class="table-wrap">
      <div class="table-caption" id="oracle"><strong>Table 5.</strong> Exhaustive offline comparison with the 248,320-row BF16 reference on matched Wave 22 replays, including the short greedy and edit controls. Guard-forced tokens have no projected winner and are excluded.</div>
      <table class="booktabs" aria-labelledby="oracle">
        <thead>
          <tr><th scope="col">Quantity checked</th><th class="num" scope="col">Projected rows</th><th class="num" scope="col">Comparisons</th><th class="num" scope="col">Misses</th></tr>
        </thead>
        <tbody>
          <tr><td>Greedy winner</td><td class="num">109,904</td><td class="num">109,904</td><td class="num">0</td></tr>
          <tr><td>Stochastic Top-20 ranks and scores</td><td class="num">220,389</td><td class="num">4,407,780</td><td class="num">0</td></tr>
        </tbody>
      </table>
    </div>

    <h3>4.4 What 100% agreement establishes</h3>
    <p>All 165 scored and control requests reproduced in separate processes in the final replay suite. Per-step LM-head verification agreed with exhaustive BF16 on <strong>100% of the audited comparisons</strong>. The reference receives the very same hidden row as the candidate. It cannot detect a change in the hidden row itself.</p>
    <p>Changing the tile width changes which rows share an expert and can change the order of FP32 accumulation. Floating-point addition is non-associative. Small differences can propagate through recurrent state for many steps before changing a token. In the ordered 20-row tree versus \(M=1\) control with a shared algorithm table, the first hidden-state fingerprint changed at zero-based position 471. The token streams first differed at position 512. Both heads could select the correct BF16 winner for their own inputs.</p>
    <p>For a fixed target distribution \(p\) and a proposal \(q\), rejection sampling recovers \(p\) because the mass accepted at token \(v\) plus the residual mass is \(\min(p_v,q_v)+[p_v-q_v]_+=p_v\). Applying that identity across two executions requires identical conditional targets at every shared prefix. The width comparison shows how this premise can fail. We make no universal claim of zero total variation or zero KL divergence.</p>

    <h2 id="sec-5">5. Long-horizon multimodal coding agents and reproducibility</h2>
    <p>A developer may send a screenshot, ask for a change, run a tool and then revisit an earlier branch. At 150K tokens, reconstructing history on every turn would dominate the interaction. V8.0 keeps the state needed to resume a prefix, isolates small background requests and initializes the vision encoder before the first user request.</p>

    <h3>5.1 Deterministic 64-row prefix boundaries</h3>
    <p>Truncating a KV cache leaves a Gated DeltaNet recurrence at the wrong time step. The engine snapshots GDN, KV and QSA together at eligible turn boundaries aligned to absolute 64-row blocks. For a matching prefix of length \(P\), the last complete block ends at \(B=64\lfloor P/64\rfloor\). If that snapshot is available, at most \(P-B\leq63\) shared rows need to be replayed. Exact prompt and post-decode snapshots provide additional restore points. The boundary rule is deterministic even when the arithmetic caveat in Section 4 applies.</p>
    <p>With <code>title_fast=1</code>, short title-generation requests of up to 2,048 tokens use a utility slot in the continuous batch. If the conversation slot is the only free one, a title may wait. In the web test, a 430-token title request ran between two turns. The follow-up reused 11,292 tokens and reached its first token in 42.2 ms.</p>

    <h3>5.2 A 61-turn session and a separate image probe</h3>
    <p>The live multimodal coding session reached <strong>155K</strong> context. At 140K–154K, we observed <strong>263–290 tok/s</strong> during decode at \(T=1.0\). Warm follow-ups took <strong>39.7–42.2 ms</strong> to first token. These measurements describe turns with reusable context. Table 3 gives cold-start and exact-replay controls.</p>
    <p>The HTTP frontend preloads the 333 tensors of <code>Qwen4ExpVisionModel</code> on <code>cuda:0</code> before accepting traffic. In a separate two-color <strong>1280 &times; 720</strong> PNG test the encoder took <strong>197.9 ms</strong>. The full request took 554 ms and correctly identified both colors. This probe covers image ingestion and latency. A broader visual reasoning evaluation remains open.</p>

    <h3 id="reproduce">5.3 Reproducing the measurements</h3>
    <p>Record the tag, expert pair, frontend, cache state and context limit with each result. For Table 1, run the stock seven lanes at suite revision <code>5f2ec1a830e6</code> on a fresh instance, followed by QuickGate on that same instance. Separate code, prose and structured decode. Retain completion gates, cache counts and failures. The launcher checks and QuickGate alone cover only part of this protocol.</p>
{V80_REPRO}

    <h3>5.4 Acknowledgments</h3>
    <p>We thank the Qwen team and the authors of QTIP, block-diffusion drafting and speculative sampling. <a href="https://github.com/Blackwellboy">@Blackwellboy</a> contributed changes through pull requests #10, <a href="https://github.com/Aldrise/aldrise-qwen4-spark/pull/12">#12</a> (prefix archive preflight), #13 and #14. <a href="https://github.com/Aldrise/aldrise-qwen4-spark/issues/7">@heavensea</a> identified inconsistent reasoning limits between scalar and batched generation. <a href="https://github.com/Aldrise/aldrise-qwen4-spark/issues/6">@boxabirds</a> helped improve sentence endings at the reasoning limit and handling of incomplete reasoning in earlier turns.</p>
    <p>Earlier reports cover the <a href="/releases/v5-8-5/">V5.8.5 architecture</a> and <a href="/releases/v5-9/">V5.9.2 serving and prefill results</a>. See <a href="/open-source/#citation">Open source</a> for the V8.0 citation.</p>
""".replace("{V80_TITLE}", V80_TITLE).replace("{V80_SOURCE}", V80_SOURCE).replace(
    "{V80_WEIGHTS}", V80_WEIGHTS
).replace("{V80_REPRO}", V80_REPRO)

# ---------------------------------------------------------------------------
# V8.1 technical release notes (/releases/v8-1/)
# ---------------------------------------------------------------------------
V81_COMPARISON = [
    ("Routed experts", "OSAQ-295", "OSAQ-10", "OSAQ-295"),
    ("KV cache", "FP8", "BF16", "FP8"),
    ("NVFP4 GDN exclusions, early/late", "14/14", "14/14", "8/8"),
    ("Cold prefill at 8K", "14,012", "15,154", "15,115"),
    ("Cold prefill at 32K", "15,046", "15,362", "15,663"),
    ("Cold prefill at 64K", "15,243", "15,373", "15,654"),
    ("Cold prefill at 128K", "15,041", "15,155", "15,454"),
    ("Cold prefill at 256K", "14,608", "13,854", "14,928"),
    ("Cold prefill at 1M", "11,396", "10,479", "11,154"),
    ("1M time to first token", "89.116 s", "96.914 s", "91.044 s"),
    ("Code decode", "284.97", "210.73", "276.14"),
    ("Prose decode", "158.33", "106.01", "134.69"),
    ("Structured output", "455.33", "340.10", "412.71"),
    ("Decode gates", "14/15", "15/15", "15/15"),
    ("Staggered C4, median wall time", "11.587 s", "13.440 s", "11.777 s"),
    ("Aggregate, 1 request", "190.49", "134.32", "181.26"),
    ("Aggregate, 2 requests", "232.37", "171.28", "222.39"),
    ("Aggregate, 4 requests", "335.81", "262.59", "307.01"),
    ("Aggregate, 8 requests", "498.29", "337.37", "423.57"),
    ("Executable quality", "9/12", "11/12", "10/12"),
    ("Go worker pool", "Pass", "Pass", "Pass"),
    ("Go transfer ledger", "Fail", "Pass", "Pass"),
    ("Statement redaction", "Fail", "Pass", "Fail"),
    ("Security boundary", "Fail", "Fail", "Fail"),
    ("Two-hop needles", "24/24", "24/24", "24/24"),
    ("Mean NLL, short mix", "1.333323", "1.335501", "1.324830"),
    ("Mean NLL, 32K document", "0.621354", "0.618869", "0.620499"),
    ("QuickGate code canaries", "7/8", "8/8", "8/8"),
    ("1M QuickGate", "7/8, 1 warn", "8/8, 0 warn", "8/8, 0 warn"),
    ("Quality points", "19.7", "23.3", "21.7"),
    ("Fidelity points", "19.9", "19.9", "20.0"),
    ("Staggered C4 points", "20.0", "20.0", "20.0"),
    ("Prefill points", "15.0", "15.0", "15.0"),
    ("Decode points", "11.3", "8.1", "10.2"),
    ("Concurrency points", "6.8", "4.8", "5.9"),
    ("SparkIndex", "92.6", "91.1", "92.8"),
]

def comparison_rows():
    section_starts = {"Cold prefill at 8K", "Code decode", "Staggered C4, median wall time",
                      "Executable quality", "Quality points", "SparkIndex"}
    rows = []
    for metric, *values in V81_COMPARISON:
        cls = ' class="section-start"' if metric in section_starts else ""
        cells = "".join(f'<td class="num">{value}</td>' for value in values)
        rows.append(f'          <tr{cls}><th scope="row">{metric}</th>{cells}</tr>')
    return "\n".join(rows)

V81_REPRO = f"""    <p>Use a DGX Spark with CUDA 13, GNU Make, a C++17 compiler, Docker and NVIDIA Container Toolkit. The <a href="{V81_SOURCE}">build guide</a> lists the Python dependencies and runtime image. Start from the release tag and build the unified engine.</p>
    <pre><code>git clone --branch v8.1.0 https://github.com/Aldrise/aldrise-qwen4-spark.git
cd aldrise-qwen4-spark
make -j4</code></pre>
    <p><strong>Upgrading from V8.0?</strong> Keep the pinned RadixArk checkpoint and your existing sidecar directory. V8.1 reuses all 40 files in <a href="{V81_FILES}/SHA256SUMS.sidecars"><code>SHA256SUMS.sidecars</code></a>. That means <strong>0 GB of new weights</strong> for a complete V8.0 installation. For a partial installation, check that you have the OSAQ-295 pair or select a matching pair with <code>MOE_VARIANT</code>.</p>
    <p><strong>First installation?</strong> Install the Hugging Face CLI, then run <code>./scripts/setup_and_download.sh</code> to fetch the pinned checkpoint and <a href="{V81_WEIGHTS}">sidecars</a>. Set <code>QUANT_CAL</code> if the sidecars live outside the default cache.</p>
    <p>Run the offline hash check once, then start the default FP8 service on a dedicated machine with a free port.</p>
    <pre><code>./scripts/start_aldrise_v8.sh --check --verify-hashes
./scripts/start_aldrise_v8.sh</code></pre>
    <p>To use BF16, stop the existing service before launching <code>KV_DTYPE=bf16 ./scripts/start_aldrise_v8.sh</code>. Both formats use the same executable.</p>"""

REPORT_V81_BODY = f"""    <div class="eyebrow-date"><time datetime="2026-12-14">14 December 2026</time> &middot; Technical release notes</div>
    <h1 class="article-title">{V81_TITLE}</h1>
    <p class="release-lead">V8.1 reads 32,768 uncached tokens in <strong>2.09 seconds</strong> and generates code at <strong>276.1 tok/s</strong> on one NVIDIA DGX Spark. A single CUDA executable changes how many experts verify a token when the model moves from reasoning to its answer.</p>
    <div class="article-meta-bar">
      <a href="#comparison">V8.0 comparison</a>
      <a href="#upgrade">Upgrade guide</a>
      <a href="{V81_SOURCE}">GitHub <code>v8.1.0</code></a>
      <a href="{V81_WEIGHTS}">Hugging Face</a>
    </div>
{V81_FILM}

    <h2 id="routing">How phase-routed MoE verification works</h2>
    <p>In <a href="/releases/v8-0/">V8.0</a>, the choice of engine build determined how many experts would check a proposed token. V8.1 can change that choice within a single reply. It tracks the phase of each sequence independently, including when several requests share a batch.</p>
    <ol>
      <li><strong>Prompt.</strong> The mixture-of-experts (MoE) router selects eight experts per token. The last prompt row predicts the first output token. Teacher-forced log probabilities also use Top-8.</li>
      <li><strong>Reasoning.</strong> Within <code>&lt;think&gt;</code>, the default verifier uses Top-12 with Eq. 4 weighting. It keeps the original eight weights and divides the next four scores by the same normalization factor. The shared expert remains separate.</li>
      <li><strong>Answer.</strong> At <code>&lt;/think&gt;</code>, speculative acceptance stops at the boundary. Verification resumes with Top-8, so proposals made under the wider policy cannot carry over unchecked into the answer.</li>
    </ol>
    <p>Four resident specialists propose continuations. Both phases use a depth-10 proposal tree that narrows from 20 rows to 10. To compare fixed widths with the same binary, set <code>MOE_DECODE_TOPK=8</code> for Top-8 throughout or <code>MOE_DECODE_TOPK=12 MOE_DECODE_THINKING_ONLY=0</code> for all-decode Top-12.</p>

    <h2 id="prefill">Why 32K cold prefill reached 15,663 tok/s</h2>
    <p>Processing a large prompt gives the GPU many rows to multiply by each expert matrix. V8.1 uses disaggregated NVFP4 expert weights for eligible prompt blocks with <code>M &gt;= 128</code> rows. During decode, the smaller groups favor compressed QTIP weights. Both representations live on the same GB10.</p>
    <p>Dense prefill uses FP8 with one exception. For full 8,192-row chunks, the engine runs the Gated DeltaNet (GDN) QKVZ projection in NVFP4 on interior layers. The <strong>8/8 schedule</strong> keeps the first eight and last eight layers in FP8. V8.0 excluded fourteen layers at each end. Smaller chunks keep FP8 dense projections throughout.</p>
    <p>The engine also defers the shared expert gate on eligible full chunks. It combines the eight routed outputs in four fixed pairs and applies the shared gate during that reduction. This preserves the BF16 rounding step while avoiding a separate pass over the activations.</p>
    <p>Cold rates were <strong>15,115 tok/s at 8K</strong>, <strong>15,663 tok/s at 32K</strong>, <strong>15,654 tok/s at 64K</strong> and <strong>15,454 tok/s at 128K</strong>. At 1,015,527 tokens, QuickGate measured <strong>11,154 tok/s</strong> and 91.044 seconds to the first token.</p>

    <h2 id="comparison">V8.0 and V8.1 on one DGX Spark</h2>
    <p>In a local SparkModelBench preview, V8.1 scored <strong>92.8 SparkIndex</strong> and ranked first among Qwen4-35B-A3B entries. The <a href="https://github.com/Enntity/sparkmodelbench/pull/93">published V8.0 standard result</a> scored 92.6 at release. With the updated speed references in the V8.1 preview, that same run scores 92.3.</p>
    <p>V8.1 passed the Go transfer ledger and all 15 decode checks. V8.0 standard retained higher throughput on cold code and eight simultaneous requests. V8.0 precision passed one more quality task than V8.1.</p>
    <div class="table-wrap" tabindex="0" role="region" aria-labelledby="results">
      <div class="table-caption" id="results"><strong>Table 1.</strong> Each column represents a separate seven-lane SparkModelBench run followed by 1M QuickGate. Rates are in tok/s. Lower values are better for elapsed time and negative log-likelihood (NLL). SparkIndex and component scores use the respective release snapshots and round independently.</div>
      <table class="booktabs release-comparison" aria-labelledby="results">
        <thead>
          <tr><th scope="col">Measurement</th><th scope="col" class="num">V8.0 standard</th><th scope="col" class="num">V8.0 precision</th><th scope="col" class="num">V8.1</th></tr>
        </thead>
        <tbody>
{comparison_rows()}
        </tbody>
      </table>
    </div>
    <p><strong>What the suite measured.</strong> Each cold rate through 256K is the median of three prompts reporting zero cached tokens. Each had a separate immediate replay. The 1M result is one QuickGate prompt. RigMark measures single-stream decode after the first token. Aggregate rates include scheduling and prefill.</p>
    <p><strong>Quality and fidelity.</strong> V8.1 passed 10/12 quality tasks. Statement redaction passed 15 of 21 checks and the security-boundary response missed the grader’s refusal criterion. The run retrieved all 24 two-hop needles and earned <strong>20.0/20.0 fidelity</strong> with finite log probabilities at all 55,671 scored positions. These results leave open whether different batch and verification widths produce identical distributions.</p>
    <p><strong>Warm multi-turn coding.</strong> The separate live coding example reached <strong>308.5 tok/s</strong> with prefix reuse. At 15K context, a warm follow-up took <strong>40 ms</strong> to first token (TTFT). The SparkIndex calculation uses the cold code median of 276.1 tok/s. A separate 1280 &times; 720 image check on the same service as the suite took 176.47 ms to encode.</p>

    <h2 id="memory">Choosing a cache format at launch</h2>
    <p>Set <code>KV_DTYPE=fp8</code> for the measured default or <code>KV_DTYPE=bf16</code> for a BF16 key/value cache. With BF16, direct prefill can use a private E4M3 copy for sparse attention. CUDA virtual memory management (VMM) maps the pages on demand, up to <strong>3.125 GiB</strong> for one shared mirror.</p>
    <p>The mirror serves blocks of at least 8,192 rows ending within the first 327,680 tokens. Later or smaller blocks read BF16 directly. A slot change or prefix restore rebuilds the copy from BF16. Decode and snapshots retain BF16. FP8 uses its own cache directly.</p>
    <p>The 1,048,576-token budget covers one long sequence with room reserved for seven shorter slots. The engine caps its prefix archive at 2,048 MiB and skips archiving complete misses. Immediate prefix reuse remains available.</p>

    <h3>Startup and page-cache reclamation</h3>
    <p>The default preflight checks sidecar byte counts, checkpoint metadata and the presence of all 11 shards. The release demo shows a <strong>0.08 s</strong> preflight. A full integrity check with <code>--verify-hashes</code> reads the selected files and takes longer.</p>
    <p>After loading the engine and vision model, the launcher asks Linux to release clean file-cache pages with <code>POSIX_FADV_DONTNEED</code>. The demo reports <strong>+36 GiB</strong> of immediately free memory. The amount depends on prior cache residency. Because Linux already counts reclaimable pages as available, this change in free memory does not increase physical capacity.</p>

    <h2 id="upgrade">Upgrade and reproduce</h2>
{V81_REPRO}
    <h3>Check the measurements</h3>
    <p>The V8.1 run used OSAQ-295, FP8 KV, K7 dense decode, PCA-32 and the <a href="{V81_FILES}/unified_decode.env">release settings</a>. One engine and HTTP frontend served all seven lanes of <a href="https://github.com/Enntity/sparkmodelbench/tree/5f2ec1a830e63840f5a6c13a5fa0977f0d64f097">SparkModelBench</a>, then QuickGate and the vision check without a restart. QuickGate passed 8/8 with zero warnings and zero failures.</p>
    <p>Run the client against a dedicated test service in an isolated environment. Gate 7 executes generated code.</p>
    <pre><code>python3 eval/aldrise_quickgate.py --url http://127.0.0.1:8014 --ctx-max 1000000</code></pre>
    <p>The <a href="https://github.com/Aldrise/sparkmodelbench/blob/f1319f8eea9dd38bf32a396d676d636c43c739c7/leaderboard/runs/qwen4-35b-a3b-aldrise-v81/result.json">seven-lane result</a> records the measured configuration. The release updates preflight checks and documentation after the run. All 137 build inputs match the measured build. The SHA-256 digests below identify the executable and the original result file.</p>
    <ul>
      <li>Engine <code>a5152bc8cfe4c26b131c2d5ef55fd4be89f872260f0258f9a62c2fd9657fcede</code></li>
      <li>Result <code>774ce710093682360ee580806f9805ba34e34927d76a9ebee1e48d056663646a</code></li>
    </ul>
    <p><a href="/releases/v8-0/">V8.0 architecture paper</a> &middot; <a href="/releases/">All releases</a></p>
"""

# ---------------------------------------------------------------------------
# V8.2 technical release notes (/releases/v8-2/)
# ---------------------------------------------------------------------------
V82_REPRO = f"""    <p>Use a DGX Spark with CUDA 13, GNU Make, and a C++17 compiler (<code>libibverbs-dev</code> enables <code>build/libspark_rdma_tp3.so</code> for 2-to-4-Spark clusters). Clone the <code>v8.2.0</code> tag and build all native targets:</p>
    <pre><code>git clone --branch v8.2.0 https://github.com/Aldrise/aldrise-qwen4-spark.git
cd aldrise-qwen4-spark
make -j4</code></pre>
    <p><strong>Upgrading from V8.0 or V8.1?</strong> Reuse your existing checkpoint (either the 11-shard RadixArk or 4-shard NVIDIA NVFP4 snapshot) and all 40 files in <a href="{V82_FILES}/SHA256SUMS.sidecars"><code>SHA256SUMS.sidecars</code></a>—<strong>0 GB of new weights</strong> are required. New installations can run <code>./scripts/setup_and_download.sh</code>.</p>
    <p>Verify checksums offline and start the bare-metal C++17 stack (zero Docker, zero Python runtime):</p>
    <pre><code>./scripts/start_aldrise_v82_native.sh --check --verify-hashes
./scripts/start_aldrise_v82_native.sh</code></pre>
    <p>When GPU-preloaded multimodal vision (<code>Qwen4ExpVisionModel</code>) is required, launch the companion containerized frontend with <code>./scripts/start_aldrise_v8.sh</code>. For 2, 3, or 4 DGX Sparks connected over 200 Gb/s RoCE v2, see <a href="{V82_FILES}/docs/MULTI_TP_TOOLS.md"><code>docs/MULTI_TP_TOOLS.md</code></a> and <code>scripts/aldrise_q4_cluster.py</code>.</p>"""

REPORT_V82_BODY = f"""    <div class="eyebrow-date"><time datetime="2026-12-16">16 December 2026</time> &middot; Technical release notes</div>
    <h1 class="article-title">{V82_TITLE}</h1>
    <p class="release-lead">ALDRISE Engine V8.2 strips Docker and Python out of the serving critical path on 1&times; NVIDIA DGX Spark—reaching <strong>414.9 tok/s</strong> single-stream code decode, <strong>437.4 tok/s</strong> across eight concurrent streams, <strong>15,828 tok/s</strong> cold prefill at 64K (<strong>11,555 tok/s</strong> at 1M), and <strong>~57 ms</strong> warm multi-turn TTFT out to 434K tokens—while scaling a single binary across 1 to 4 Sparks over 200 Gb/s RoCE v2 (<strong>551.9 tok/s</strong> at TP=4).</p>
    <div class="article-meta-bar">
      <a href="#tokenizer">ARMv9 NEON tokenizer</a>
      <a href="#kernels">0-ULP kernels</a>
      <a href="#scaling">TP=1..4 benchmarks</a>
      <a href="#upgrade">Install &amp; upgrade</a>
      <a href="{V82_SOURCE}">GitHub <code>v8.2.0</code></a>
      <a href="{V82_WEIGHTS}">Hugging Face</a>
    </div>
{V82_FILM}

    <h2 id="tokenizer">1. Native C++17 HTTP/SSE frontend &amp; 357.1M tok/s ARMv9 NEON tokenizer</h2>
    <p>On long-horizon coding-agent conversations (50+ turns across 100K&ndash;434K tokens of repository history), OpenAI-compatible clients resend the full message array on every turn. Even when GPU prefix snapshots hit 99%+ of the prompt, single-threaded CPU re-tokenization and JSON AST allocation previously consumed 120&ndash;188 ms per turn—accounting for the majority of warm time to first token.</p>
    <p>V8.2 ships a standalone zero-dependency C++17 frontend (<code>build/q4_http</code>, launched via <code>scripts/start_aldrise_v82_native.sh</code>) supporting <code>/v1/chat/completions</code>, <code>/v1/completions</code>, <code>/v1/messages</code>, <code>/v1/messages/count_tokens</code>, <code>/tokenize</code>, <code>/v1/models</code>, and <code>/metrics</code> directly over the binary Unix-domain IPC socket:</p>
    <ul>
      <li><strong>64-byte single-cacheline lock-free word cache:</strong> A shared 131,072-slot (<code>8.0 MiB</code>) seqlock memoization table caches inline BPE token IDs for recurring identifier and prose words with zero mutex contention.</li>
      <li><strong>Parallel 9-core Grace ARMv9 BPE dispatch:</strong> Large inputs split on mathematically invariant newline + printable-ASCII boundaries across 9 physical Grace ARMv9 cores within ALDRISE&rsquo;s 10-core CPU slice, paired with flat integer-ID merge tables and 16-byte ARMv9 NEON JSON and delimiter scanners.</li>
      <li><strong>Bit-exact parity &amp; direct token-array ingest:</strong> Verified 100.000% bit-identical across 1,492,101 tokens while accelerating 1M-token chat encoding from 188.4 ms to <strong>2.80 ms</strong> (<strong>357.1M tok/s</strong>, 67&times; faster). Pre-tokenized integer arrays bypass AST node allocation entirely (<strong>&minus;296 MiB</strong> heap churn, <strong>6 ms / 43.1M tok/s</strong> warm 256K prefix replay), holding warm coding-agent TTFT flat at <strong>~57 ms</strong> out to <strong>434,000 tokens</strong>.</li>
    </ul>

    <h2 id="kernels">2. 0-ULP 16-segment SoA <code>lm_head</code> bounds &amp; single-kernel QSA Top-512</h2>
    <p>V8.2 lands two exact GPU kernel upgrades that apply across both <code>TP = 1</code> and multi-Spark <code>TP = 2..4</code> without altering model outputs:</p>
    <ul>
      <li><strong>16-segment L2-resident SoA Cauchy&ndash;Schwarz bounds:</strong> Tightens certified vocabulary pruning from a single 2,048-channel row norm to 16 outward-rounded 128-channel segment norms stored in unit-stride coalesced SoA <code>__half2</code> layout (<strong>15.89 MiB</strong>, resident inside GB10&rsquo;s 24 MiB L2 cache) plus a 256-byte pre-refinement global bound sync on multi-Spark rings. Preserves exact greedy and stochastic top-k winners with bit-identical teacher-forced NLL (<code>1.324830</code> short / <code>0.620499</code> 32K long, 0 register spills).</li>
      <li><strong>Single-kernel register-cached QSA <code>Top-512</code> selector:</strong> Replaces 40 per-step radix-sort kernel launches and global histogram atomics on long-context sparse-attention decode with one warp-cooperative top-512 selection kernel, sustaining <strong>242&ndash;254 tok/s</strong> single-stream decode across 12K&ndash;47K context on one Spark.</li>
    </ul>

    <h2 id="scaling">3. Single-Spark performance &amp; unified TP=1..4 slice-on-load RoCE v2 scaling</h2>
    <p>A single <code>build/q4_engine</code> binary now runs across 1, 2, 3, or 4 NVIDIA DGX Sparks interconnected over 200 Gb/s ConnectX-7 RoCE v2 (<code>build/libspark_rdma_tp3.so</code>). Every rank reads the standard <code>TP = 1</code> checkpoint and V8 sidecar directory and slices its own tensor-parallel shard on load—requiring zero pre-sharded weight files. On 3-Spark clusters, the transport probes all links at startup and automatically configures either a closed 3-node ring or a 2-hop relay hub.</p>

    <div class="table-wrap" tabindex="0" role="region" aria-labelledby="v82-tp-table">
      <div class="table-caption" id="v82-tp-table"><strong>Table 1.</strong> Measured ALDRISE Engine V8.2 performance across 1, 2, 3, and 4 NVIDIA DGX Sparks (<code>GB10 sm_121a</code>) from a single binary and standard <code>TP = 1</code> weight directory.</div>
      <table class="booktabs release-comparison" aria-labelledby="v82-tp-table">
        <thead>
          <tr><th scope="col">Workload / Metric</th><th scope="col" class="num">1&times; Spark (TP=1)</th><th scope="col" class="num">2&times; Spark (TP=2)</th><th scope="col" class="num">3&times; Spark (TP=3)</th><th scope="col" class="num">4&times; Spark (TP=4)</th></tr>
        </thead>
        <tbody>
          <tr><th scope="row">UE5.8 C++ code decode (pure / E2E)</th><td class="num"><strong>414.9 tok/s</strong></td><td class="num">434.2 tok/s</td><td class="num">395.7 tok/s</td><td class="num"><strong>551.9 / 502.5 tok/s</strong></td></tr>
          <tr><th scope="row">C++20 lock-free ring decode</th><td class="num">358.4 tok/s</td><td class="num">383.0 tok/s</td><td class="num">351.2 tok/s</td><td class="num">405.9 tok/s</td></tr>
          <tr><th scope="row">Systems prose decode</th><td class="num">134.7 tok/s</td><td class="num">154.6 tok/s</td><td class="num">192.8 tok/s</td><td class="num">145.1 tok/s</td></tr>
          <tr><th scope="row">Short-prompt median SSE TTFT</th><td class="num">28.4 ms</td><td class="num">25.5 ms</td><td class="num">30.1 ms</td><td class="num"><strong>22.3 ms</strong></td></tr>
          <tr class="section-start"><th scope="row">1&times; Spark cold prefill (64K / 128K / 256K / 1M)</th><td class="num" colspan="4"><strong>15,828</strong> / <strong>15,594</strong> / <strong>15,059</strong> / <strong>11,555 tok/s</strong> (87.1 s across 1,006,810 tokens)</td></tr>
          <tr><th scope="row">1&times; Spark 8-stream aggregate code decode</th><td class="num" colspan="4"><strong>437.4 tok/s</strong> median (<strong>451.2 tok/s</strong> peak)</td></tr>
          <tr><th scope="row">1&times; Spark warm 50-turn 434K-token agent TTFT</th><td class="num" colspan="4"><strong>~57.4 ms flat</strong> (<strong>357.1M tok/s</strong> ARMv9 NEON BPE &middot; <strong>43.1M tok/s</strong> 256K prefix replay)</td></tr>
        </tbody>
      </table>
    </div>

    <h2>4. First-token chat <code>logprobs</code>, checkpoint compatibility &amp; runtime controls</h2>
    <ul>
      <li><strong>First-token <code>/v1/chat/completions</code> <code>logprobs</code> (<code>top_logprobs 0..20</code>):</strong> Supported across both native <code>build/q4_http</code> and <code>server/server_ipc.py</code> for router and classifier workloads (<code>max_tokens: 1</code>, <code>stream: false</code>, <code>enable_thinking: false</code>), computing exact BF16 <code>lm_head</code> logits and FP64 log-softmax over all 248,320 tokens even on full prefix-cache hits.</li>
      <li><strong>4-shard NVIDIA &amp; 11-shard RadixArk NVFP4 support + UMA page-cache eviction:</strong> Both launchers validate and load either checkpoint layout out of the box and immediately invoke <code>POSIX_FADV_DONTNEED</code> after <code>/health</code> readiness to preserve 42+ GiB of free unified memory headroom.</li>
      <li><strong>Selective dense keep-out &amp; reasoning controls:</strong> Preserves caller <code>Q4_*</code> environment overrides (<code>Q4_MAX_THINK_TOKS</code>, <code>Q4_THINK_LOOP_BREAK</code>, <code>Q4_QTIP_KEEP_OUT_*</code>, <code>Q4_W10_GDN_PIPE</code>, <code>Q4_PF_SNAP_TAIL</code>) across launcher defaults, alongside offline single-GPU sharding verification via <code>build/tp_slice_parity</code> (~175 ms).</li>
    </ul>

    <h2 id="upgrade">5. Install, upgrade &amp; acknowledgments</h2>
{V82_REPRO}
    <p>Thanks to community contributors <a href="https://github.com/GottZ">@GottZ</a> (<a href="https://github.com/Aldrise/aldrise-qwen4-spark/pull/26">#26</a>, <a href="https://github.com/Aldrise/aldrise-qwen4-spark/issues/25">#25</a>) and <a href="https://github.com/Blackwellboy">@Blackwellboy</a> (<a href="https://github.com/Aldrise/aldrise-qwen4-spark/pull/15">#15</a>&ndash;<a href="https://github.com/Aldrise/aldrise-qwen4-spark/pull/21">#21</a>) for first-token chat log-probabilities, selective dense keep-out controls, socket retry hardening, and launcher overrides.</p>
    <p><a href="/releases/v8-1/">V8.1 release notes</a> &middot; <a href="/releases/v8-0/">V8.0 architecture paper</a> &middot; <a href="/releases/">All releases</a></p>
"""

# ---------------------------------------------------------------------------
# Page 5: Open source (/open-source/)
# ---------------------------------------------------------------------------
OPENSOURCE_BODY = f"""    <h1 class="page-title">Open source</h1>
    <p class="page-deck">Build <a href="/releases/v8-2/">ALDRISE Engine V8.2</a> for Qwen4-35B-A3B on 1 to 4 NVIDIA DGX Sparks.</p>
    <p>{V82_LINKS} &middot; <a href="/releases/v8-2/#scaling">Benchmarks</a></p>

    <h2>Run V8.2 on DGX Spark</h2>
{V82_REPRO}
    <p>The native C++17 frontend supports OpenAI chat and completions, Anthropic Messages, streaming, tools, first-token chat <code>logprobs</code>, and <code>/tokenize</code> with zero Docker or Python runtime dependencies; the companion containerized frontend adds GPU-preloaded <code>Qwen4ExpVisionModel</code> image support. The engine uses the Apache-2.0 license. Checkpoint and sidecar licenses apply separately.</p>
    <p>Looking for earlier guides? See the <a href="/releases/v8-1/#upgrade">V8.1 release notes</a> or the <a href="/releases/v8-0/#reproduce">V8.0 architecture paper</a>.</p>

    <h2 id="citation">Cite this work</h2>
    <pre><code>@misc{{aldrise2026v82,
  title  = {{{V82_TITLE}}},
  author = {{{{ALDRISE}}}},
  year   = {{2026}},
  month  = dec,
  note   = {{Technical release notes, ALDRISE Engine V8.2}},
  url    = {{https://aldrise.com/releases/v8-2/}}
}}</code></pre>
    <pre><code>@misc{{aldrise2026v81,
  title  = {{{V81_TITLE}}},
  author = {{{{ALDRISE}}}},
  year   = {{2026}},
  month  = dec,
  note   = {{Technical release notes, ALDRISE Engine V8.1}},
  url    = {{https://aldrise.com/releases/v8-1/}}
}}</code></pre>
    <pre><code>@misc{{aldrise2026v80,
  title  = {{{V80_TITLE}}},
  author = {{{{ALDRISE}}}},
  year   = {{2026}},
  month  = dec,
  note   = {{Technical report, ALDRISE Engine V8.0}},
  url    = {{https://aldrise.com/releases/v8-0/}}
}}</code></pre>

    <h2>Report a problem</h2>
    <p>Open an issue on <a href="https://github.com/Aldrise/aldrise-qwen4-spark/issues" target="_blank" rel="noopener">GitHub</a> with your ALDRISE QuickGate output, hardware, and driver versions so others can find the fix. For anything that shouldn&rsquo;t be public, write to <a href="mailto:contact@aldrise.com">contact@aldrise.com</a>.</p>
"""

# ---------------------------------------------------------------------------
# Page 6: About (/about/)
# ---------------------------------------------------------------------------
ABOUT_BODY = """    <h1 class="page-title">About ALDRISE</h1>
    <p class="page-deck">Aldridge Research in Intelligent Systems Engineering</p>

    <div class="grid-2">
      <div>
        <p>ALDRISE is an independent, founder-led research company working on one question: how much capable AI can run on hardware that a person or a small team can own?</p>
        <p>Today that means building the <strong>ALDRISE Engine</strong>—making frontier open models fast on a single NVIDIA DGX Spark, measured on executable coding and reasoning tests. We release the ALDRISE Engine, model-specific weight distributions, and <strong>ALDRISE QuickGate</strong> so anyone with the same hardware can check the numbers.</p>
      </div>
      <div>
        <p><strong>Report speed with accuracy.</strong> A throughput figure means little without the quality and protocol it was measured at, so we publish all three from the same build.</p>
        <p><strong>Publish what failed.</strong> Every release lists the optimizations we tried and rejected, and the tests that caught them.</p>
        <p><strong>Open by default.</strong> We publish the engine source under Apache-2.0. The <a href="/open-source/">installation guide</a> links to the weights, checksums and validation tools.</p>
        <p><strong>Reproducible on your desk.</strong> The <a href="/releases/v8-0/#reproduce">V8.0 protocol</a> specifies how to build both modes and check them with QuickGate.</p>
      </div>
    </div>

    <h2 style="margin-bottom:8px;">People</h2>
    <hr class="section-rule">
    <h3 style="font-size:24px; margin-top:16px; margin-bottom:4px;">Robert Aldridge</h3>
    <div style="font-size:13.5px; color:var(--ink-muted); margin-bottom:10px;">Founder</div>
    <p>Robert founded ALDRISE and leads its research and engineering.</p>

    <h2>Work with us</h2>
    <p>We&rsquo;re open to research collaborations, hardware partnerships, and evaluation work on inference for constrained hardware. Write to <a href="mailto:contact@aldrise.com">contact@aldrise.com</a> or use the <a href="/contact/">contact form</a>.</p>
"""

# ---------------------------------------------------------------------------
# Page 7: Contact (/contact/)
# ---------------------------------------------------------------------------
CONTACT_BODY = """    <h1 class="page-title">Contact</h1>
    <p class="page-deck">Aldridge Research in Intelligent Systems Engineering</p>

    <div class="grid-2">
      <div>
        <p>For research collaborations, hardware partnerships, press, or questions about an ALDRISE Engine release, email <a href="mailto:contact@aldrise.com">contact@aldrise.com</a> or use the form. Release news goes out on X at <a href="https://x.com/AldriseAI" target="_blank" rel="noopener">@AldriseAI</a>.</p>
      </div>
      <div>
        <p><strong>Bugs and reproduction issues</strong> go on <a href="https://github.com/Aldrise/aldrise-qwen4-spark/issues" target="_blank" rel="noopener">GitHub</a>, so others can find the fix. Please include your ALDRISE QuickGate output.</p>
      </div>
    </div>

    <form id="aldrise-contact-form" class="contact-form" data-endpoint="">
      <div class="form-group">
        <span class="form-group-label">Name</span>
        <div class="form-subrow">
          <div>
            <label class="sub-label" for="cf-first">First Name <span>(required)</span></label>
            <input id="cf-first" name="first_name" type="text" required autocomplete="given-name">
          </div>
          <div>
            <label class="sub-label" for="cf-last">Last Name <span>(required)</span></label>
            <input id="cf-last" name="last_name" type="text" required autocomplete="family-name">
          </div>
        </div>
      </div>

      <div class="form-group">
        <label class="form-group-label" for="cf-email">Email <span style="font-size:12px; color:var(--ink-faint);">(required)</span></label>
        <input id="cf-email" name="email" type="email" required autocomplete="email">
      </div>

      <div class="form-group">
        <label class="form-group-label" for="cf-msg">Message <span style="font-size:12px; color:var(--ink-faint);">(required)</span></label>
        <textarea id="cf-msg" name="message" required></textarea>
      </div>

      <button type="submit" class="btn-primary">Send message</button>
      <div id="contact-form-status" class="form-status" aria-live="polite"></div>
    </form>
"""

NOTFOUND_BODY = """    <h1 class="page-title">Page not found</h1>
    <p class="page-deck">The requested URL does not exist on aldrise.com.</p>
    <p>Return to <a href="/">Home</a>, read the <a href="/releases/v8-2/">ALDRISE Engine V8.2 release notes</a>, browse the <a href="/releases/">release archive</a> or view our <a href="/open-source/">open-source projects</a>.</p>
"""

PAGES = [
    ("index.html",                "",            V82_TITLE, "ALDRISE Engine V8.2 runs Qwen4-35B-A3B on 1 to 4 NVIDIA DGX Sparks with 414.9 tok/s single-stream code decode (437.4 tok/s 8-stream) and 15,828 tok/s 64K cold prefill on one Spark, a native C++17 server with a 357.1M tok/s ARMv9 NEON tokenizer, and 0 GB of new weights.", "/", "page-wrap", False, HOME_BODY),
    ("research/index.html",       "research",    "Research — ALDRISE", "Research on bare-metal C++17 serving, 0-ULP vocabulary bounds, phase-routed MoE verification, and multi-Spark RoCE v2 inference on DGX Spark.", "/research/", "page-wrap", False, RESEARCH_BODY),
    ("releases/index.html",       "releases",    "Releases — ALDRISE", "ALDRISE Engine V8.2 technical notes, software and model weights with the V8.1, V8.0, V5.9.2 and V5.8.5 release archive.", "/releases/", "page-wrap", False, RELEASES_BODY),
    ("releases/v8-2/index.html",  "releases",    V82_TITLE, "Native C++17 HTTP/SSE frontend, 357.1M tok/s ARMv9 NEON tokenizer (~57 ms TTFT at 434K context), 16-segment 0-ULP lm_head bounds, and unified TP=1..4 RoCE v2 scaling on NVIDIA DGX Spark.", "/releases/v8-2/", "page-wrap report-wrap", False, REPORT_V82_BODY),
    ("releases/v8-1/index.html",  "releases",    V81_TITLE, "One executable for Top-12 reasoning and Top-8 answers. Compare ALDRISE V8.1 with both V8.0 builds from 8K to 1M context on a single DGX Spark.", "/releases/v8-1/", "page-wrap report-wrap", False, REPORT_V81_BODY),
    ("releases/v8-0/index.html",  "releases",    V80_TITLE, "ALDRISE Engine V8.0 on one DGX Spark. Compare standard and precision operating modes, 15,373 tok/s NVFP4 prefill, specialist drafters and the BF16 verification audit.", "/releases/v8-0/", "page-wrap report-wrap", True, REPORT_V80_BODY),
    ("releases/v5-9/index.html",  "releases",    "ALDRISE Engine V5.9.2: #1 on SparkModelBench (96.7/100), 10,113 tok/s 32K Prefill, 226.7 ms NVMe Cold-Reboot Restore & Native Anthropic API — ALDRISE", "ALDRISE Engine V5.9.2 achieves 96.7/100 (#1) on SparkModelBench with 75.0/75.0 speed & fidelity, 10,112.5 tok/s 32K cold prefill, 226.7 ms 50K cold-reboot NVMe .asnap restore, built-in Anthropic /v1/messages SSE, 2,030.1 tok/s 64-stream serving, +0.0071 32K delta-NLL, and 309.4 tok/s cold code on one NVIDIA DGX Spark.", "/releases/v5-9/", "article-wrap", True, REPORT_V59_BODY),
    ("releases/v5-8-5/index.html","releases",    "ALDRISE Engine V5.8.5: Breaking the 273 GB/s wall — ALDRISE", "309 tok/s cold code, 1,846 tok/s repository edits, and a native 1M-token context pool for Qwen4-35B-A3B in 39.10 GiB on one NVIDIA DGX Spark.", "/releases/v5-8-5/", "article-wrap", True, REPORT_V585_BODY),
    ("open-source/index.html",    "open-source", "Open source — ALDRISE", "Build ALDRISE Engine V8.2 for 1 to 4 NVIDIA DGX Sparks with zero Docker or Python runtime dependencies and reuse V8.0/V8.1 sidecars.", "/open-source/", "page-wrap report-wrap", False, OPENSOURCE_BODY),
    ("about/index.html",          "about",       "About ALDRISE", "Aldridge Research in Intelligent Systems Engineering — independent AI systems research founded by Robert Aldridge.", "/about/", "page-wrap", False, ABOUT_BODY),
    ("contact/index.html",        "contact",     "Contact — ALDRISE", "Contact Aldridge Research in Intelligent Systems Engineering (ALDRISE).", "/contact/", "page-wrap", False, CONTACT_BODY),
    ("404.html",                  "",            "404 — ALDRISE", "Page not found on aldrise.com.", "/404.html", "page-wrap", False, NOTFOUND_BODY),
]

def main():
    for rel_path, active, title, desc, canon, wrap_cls, use_katex, body in PAGES:
        out_path = os.path.join(SITE_ROOT, rel_path)
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        html = render_page(
            active=active,
            title=title,
            description=desc,
            canonical_path=canon,
            body_html=body,
            wrap_class=wrap_cls,
            use_katex=use_katex,
        )
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(html)

    # The original V5.9.2 report used a shorter URL. Keep that canonical
    # address and serve the identical report under the full version as well.
    alias = os.path.join(SITE_ROOT, "releases", "v5-9-2")
    os.makedirs(alias, exist_ok=True)
    shutil.copyfile(os.path.join(SITE_ROOT, "releases", "v5-9", "index.html"),
                    os.path.join(alias, "index.html"))

    with open(os.path.join(SITE_ROOT, "CNAME"), "w", encoding="utf-8") as f:
        f.write("aldrise.com\n")
    with open(os.path.join(SITE_ROOT, ".nojekyll"), "w", encoding="utf-8") as f:
        f.write("")
    with open(os.path.join(SITE_ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n")

    urls = [p[4] for p in PAGES if p[0] != "404.html"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f"  <url><loc>{BASE_URL}{u}</loc></url>")
    sm.append("</urlset>\n")
    with open(os.path.join(SITE_ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm))

    print(f"Built {len(PAGES)} static pages in {SITE_ROOT}")

if __name__ == "__main__":
    main()
