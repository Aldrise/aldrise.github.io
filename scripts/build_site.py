#!/usr/bin/env python3
"""
Static generator for aldrise.com (GitHub Pages: Aldrise/aldrise.github.io).
Generates zero-build-step pure HTML5/CSS/SVG pages with shared header, footer,
OpenGraph/Twitter cards, KaTeX math (on technical reports), sitemap.xml, and CNAME.
"""
import os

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
  <meta property="og:image" content="{BASE_URL}/assets/{'og-v585.png' if canonical_path == '/releases/v5-8-5/' else 'og-v592.png'}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@AldriseAI">
  <meta name="twitter:title" content="{full_title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{BASE_URL}/assets/{'og-v585.png' if canonical_path == '/releases/v5-8-5/' else 'og-v592.png'}">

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
# Page 1: Home (/)
# ---------------------------------------------------------------------------
HOME_BODY = """    <h1 class="page-title">Aldridge Research in Intelligent Systems Engineering</h1>
    <p class="page-deck">Solving hard systems problems to make AI faster, more efficient, and more accessible.</p>

    <div class="grid-2-wide-left">
      <div>
        <p><strong>ALDRISE</strong> is an independent systems research organization focused on one question: how much capable AI can run on hardware that a person or a small team can own?</p>
        <p>Our flagship project is the <strong>ALDRISE Engine</strong>—a bare-metal C++17 and CUDA inference architecture pairing asymmetric quantization, exact speculative verification, and native million-token memory management with zero PyTorch or vLLM runtime dependency. Every release ships alongside model-specific weight distributions and <strong>ALDRISE QuickGate</strong> under Apache-2.0.</p>
      </div>
      <div>
        <div class="table-caption"><strong>Table 1.</strong> The ALDRISE software &amp; artifact stack.</div>
        <table class="booktabs kv-table">
          <tbody>
            <tr><td><strong>ALDRISE</strong></td><td>Research organization</td></tr>
            <tr><td><strong>ALDRISE Engine</strong></td><td>C++17 / CUDA inference engine &amp; execution runtime</td></tr>
            <tr><td><strong>V5.9.2</strong></td><td>Current engine release (<a href="/releases/v5-9/">V5.9.2 release note</a> &middot; <a href="/releases/v5-8-5/">V5.8.5 report</a>)</td></tr>
            <tr><td><strong>Qwen4-35B-A3B-ALDRISE-SM121</strong></td><td>30.5 GiB model weight &amp; drafter distribution (<a href="https://huggingface.co/ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121" target="_blank" rel="noopener">HF</a>)</td></tr>
            <tr><td><strong>ALDRISE QuickGate</strong></td><td>8-gate correctness, streaming &amp; speed harness</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <h2>Latest release &mdash; <a href="/releases/v5-9/">ALDRISE Engine V5.9.2: #1 on SparkModelBench (96.7/100), 10,113 tok/s 32K prefill, 226.7 ms NVMe cold-reboot restore &amp; built-in Anthropic API</a></h2>
    <p>Running <code>Qwen4-35B-A3B-ALDRISE-SM121</code> on a single NVIDIA DGX Spark (<code>GB10</code>, <code>sm_121a</code>, TP=1), <strong>ALDRISE Engine V5.9.2</strong> crosses <strong>10,112.5 tok/s</strong> 32K cold prefill (10,121.7 peak, 3.240 s TTFT; 9,364&ndash;10,113 tok/s across 8K&ndash;262K via optional disaggregated <code>PF128_MXF4</code> NVFP4 prefill in 45.80 GiB resident weights / 56.04 GiB @ 1M, alongside the compact 28.86 GiB / 39.10 GiB @ 1M QTIP-only profile), introduces <strong>226.7 ms</strong> 50K cold-reboot NVMe <code>.asnap</code> prefix state restore (<strong>220,406 effective tok/s</strong>, 28.1&times; faster across container restarts, 100% bit-exact), ships a zero-proxy <strong>Anthropic <code>/v1/messages</code> SSE endpoint</strong> for Claude Code CLI alongside OpenAI <code>/v1/*</code>, lifts 64-stream serving to <strong>2,030.1 tok/s</strong> aggregate decode (1,517.3 E2E), and sweeps <strong>#1</strong> across every speed and fidelity pillar on <a href="https://github.com/Enntity/sparkmodelbench" target="_blank" rel="noopener">SparkModelBench</a> (<strong>96.7 / 100.0 SparkIndex</strong>, 75.0 / 75.0 across all five speed &amp; fidelity pillars, <code>CALIBRATED</code> +0.0071 32K &Delta;NLL, 24/24 2-hop needles), while preserving 309.4 tok/s cold code generation and 1,539&ndash;1,847 tok/s repository edits under exact (<code>0-TV</code>) verification.</p>

    <div class="table-wrap">
      <div class="table-caption"><strong>Table 2.</strong> Single-Spark ALDRISE Engine V5.9.2 results by workload regime (1&times; DGX Spark, TP=1; 28.86 GiB compact or 45.80 GiB disaggregated prefill weights).</div>
      <table class="booktabs">
        <thead>
          <tr>
            <th>Workload Regime &amp; Benchmark</th>
            <th>Measured Quality / Fidelity</th>
            <th class="num">1&times; Spark Throughput</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>SparkModelBench (7-lane suite):</strong> Quality, 2-hop needles, NLL, C4, prefill, decode, C8</td>
            <td><strong>96.7 / 100.0 (#1)</strong> &middot; <code>CALIBRATED</code> (+0.0071 32K &Delta;NLL, 24/24 needles, 15/15 gates)</td>
            <td class="num"><strong>9,992 tok/s</strong> 32K pf &middot; <strong>16.48 s</strong> C4 &middot; <strong>463.9</strong> C8</td>
          </tr>
          <tr>
            <td><strong>Cold generation (0% source overlap):</strong> 37 Python/C++20/JS tasks</td>
            <td>100% structural pass (<code>Q4-DSpark-16</code>)</td>
            <td class="num"><strong>309.4 tok/s</strong> (327.2 C++20; 231.9 RigMark)</td>
          </tr>
          <tr>
            <td><strong>Cold prose generation (0% source overlap):</strong> Literary essays &amp; technical memos</td>
            <td>0-TV exact w.r.t. quantized target (T=0.60, dynamic 96K sub-vocab)</td>
            <td class="num"><strong>134.5 tok/s</strong> (123.5 RigMark T=0)</td>
          </tr>
          <tr>
            <td><strong>Cold generation:</strong> HumanEval / EvalPlus HumanEval+ (164 tasks)</td>
            <td><strong>93.9%</strong> (154/164) / <strong>87.8%</strong> (144/164)</td>
            <td class="num"><strong>445.4 tok/s</strong> E2E</td>
          </tr>
          <tr>
            <td><strong>Cold generation:</strong> MBPP / EvalPlus MBPP+ (378 tasks)</td>
            <td><strong>88.4%</strong> (334/378) / <strong>75.9%</strong> (287/378)</td>
            <td class="num"><strong>194.2 tok/s</strong> E2E</td>
          </tr>
          <tr>
            <td><strong>High-effort reasoning:</strong> AIME 2025 (30 tasks, 28K cap)</td>
            <td><strong>80.0%</strong> (24/30)</td>
            <td class="num"><strong>247.5 tok/s</strong> E2E</td>
          </tr>
          <tr>
            <td><strong>Graduate STEM reasoning:</strong> GPQA-Diamond (198 tasks, 12K cap)</td>
            <td><strong>75.3%</strong> (149/198)</td>
            <td class="num"><strong>178.7 tok/s</strong> E2E</td>
          </tr>
          <tr>
            <td><strong>Repository editing (high source overlap):</strong> 2K&ndash;16K file refactors</td>
            <td>0-TV exact w.r.t. quantized target (T=0.60, <code>Dual-SAM v2.1</code>)</td>
            <td class="num"><strong>1,539&ndash;1,847 tok/s</strong></td>
          </tr>
          <tr>
            <td><strong>Long-context prefill &amp; NVMe <code>.asnap</code> cold-reboot restore:</strong> 1M context pool</td>
            <td>0 cached tokens (cold) / 100% bit-exact NVMe <code>.asnap</code> across restarts</td>
            <td class="num"><strong>9,364&ndash;10,113 tok/s</strong> (8K&ndash;262K) &middot; <strong>226.7 ms</strong> 50K restore</td>
          </tr>
          <tr>
            <td><strong>Multi-stream serving &amp; dual API:</strong> 64 concurrent streams (<code>MAX_BATCH=64</code>)</td>
            <td>OpenAI <code>/v1/*</code> + native Anthropic <code>/v1/messages</code> (Claude Code CLI)</td>
            <td class="num"><strong>2,030.1 tok/s</strong> decode (1,517.3 E2E)</td>
          </tr>
        </tbody>
      </table>
    </div>

    <p><a href="/releases/v5-9/"><strong>Read the ALDRISE Engine V5.9.2 release &amp; SparkModelBench report &rarr;</strong></a> &nbsp;&middot;&nbsp; <a href="/releases/v5-8-5/">V5.8.5 full architecture paper &rarr;</a> &nbsp;&middot;&nbsp; <a href="/open-source/">3-command DGX Spark quickstart &rarr;</a></p>
"""

# ---------------------------------------------------------------------------
# Page 2: Research (/research/)
# ---------------------------------------------------------------------------
RESEARCH_BODY = """    <h1 class="page-title">Research</h1>
    <p class="page-deck">How we work, what we measure, and what we threw away.</p>

    <div class="grid-2-wide-left">
      <div>
        <p>Our work sits where model architecture meets memory bandwidth. We take one model and one machine at a time and ask how close we can get to the hardware&rsquo;s limit without losing a point of measured quality.</p>
        <p>Our flagship vehicle for this work is the <strong>ALDRISE Engine</strong>. Its current target is Qwen4-35B-A3B on a single NVIDIA DGX Spark. The model mixes recurrent and attention layers, four-stream hyper-connections, a 19 GiB embedding table, and 256 fine-grained experts. The machine has plenty of memory and very little bandwidth. Generic serving stacks struggle with that combination, which makes it a useful place to do research.</p>
      </div>
      <div>
        <div class="table-caption"><strong>Table 1.</strong> Current platform.</div>
        <table class="booktabs kv-table">
          <tbody>
            <tr><td>Machine</td><td>NVIDIA DGX Spark</td></tr>
            <tr><td>Chip</td><td>GB10 Blackwell, <code>sm_121a</code></td></tr>
            <tr><td>Memory</td><td>128 GB unified LPDDR5x</td></tr>
            <tr><td>Bandwidth</td><td>273 GB/s peak, 236 GB/s measured</td></tr>
            <tr><td>CPU</td><td>10 Cortex-X925 performance cores at 3.9 GHz</td></tr>
            <tr><td>Scale-out</td><td>Two Sparks over dual-rail 200G ConnectX-7 RoCE v2</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <h2>Method</h2>
    <div class="grid-2">
      <div>
        <p><strong>Speed is reported with accuracy and protocol.</strong> Every throughput number we publish comes from the same build, configuration, token budget, and sampling schedule as the accuracy scores beside it—with cold generation and high-overlap repository editing reported separately.</p>
        <p><strong>Graded by execution.</strong> Builds run HumanEval+, MBPP+, AIME 2025, GPQA-Diamond, our 81-task Python and C++20 suite, our 36-task competitive algorithms suite, and <strong>ALDRISE QuickGate</strong>, an 8-gate validation suite that finishes in about 34 seconds.</p>
      </div>
      <div>
        <p><strong>Proxy metrics are not enough.</strong> Perplexity and million-token needle-in-a-haystack retrieval are necessary smoke tests of numerical stability and cache addressing, not proof of reasoning fidelity; on their own they let real regressions through (Table 2).</p>
        <p><strong>Exact means exact with respect to the quantized target.</strong> When we say speculative decoding is exact (<code>0-TV</code>), we mean its output distribution is mathematically identical to the loaded quantized target model—not the unquantized BF16 checkpoint, whose quantization delta is measured separately on executable benchmarks.</p>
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
        <p><strong>Speculative decoding.</strong> Neural block-diffusion and suffix-match drafters with exact <code>0-TV</code> verification at nonzero temperature, and draft lengths calibrated to measured step latency.</p>
        <p><strong>Long context and serving.</strong> Sparse page-summarized attention, recurrent-state snapshotting, and multi-user speculative batching that keep one desktop machine useful at 1M tokens or 64 concurrent users.</p>
      </div>
    </div>

    <h2>Publications</h2>
    <p><a href="/releases/v5-9/">ALDRISE Engine V5.9.2: #1 on SparkModelBench (96.7/100), 10,113 tok/s 32K prefill, 226.7 ms NVMe cold-reboot restore &amp; built-in Anthropic API</a>. Release &amp; benchmark note, December 10, 2026.</p>
    <p><a href="/releases/v5-8-5/">ALDRISE Engine V5.8.5: Breaking the 273 GB/s wall</a>. Architecture paper and technical report, December 8, 2026.</p>
"""

# ---------------------------------------------------------------------------
# Page 3: Releases Index (/releases/)
# ---------------------------------------------------------------------------
RELEASES_BODY = """    <h1 class="page-title">Releases</h1>
    <p class="page-deck">ALDRISE Engine releases, model-specific weight distributions, and technical reports.</p>

    <hr class="section-rule">
    <div class="eyebrow-date">December 10, 2026 &middot; ALDRISE Engine Release &amp; Benchmark Report</div>
    <h2 style="margin-top:4px;"><a href="/releases/v5-9/">ALDRISE Engine V5.9.2: #1 on SparkModelBench (96.7/100), 10,113 tok/s 32K prefill, 226.7 ms NVMe cold-reboot restore &amp; built-in Anthropic API</a></h2>
    <p>Release <strong>V5.9.2</strong> (<a href="https://github.com/Aldrise/aldrise-qwen4-spark/tree/v5.9.2" target="_blank" rel="noopener"><code>v5.9.2</code></a>) crosses the <strong>10,000+ tok/s</strong> single-Spark prefill barrier on GB10 (<strong>10,112.5 tok/s</strong> 32K cold prefill in <code>B=1</code> mode, 9,364&ndash;9,992 tok/s cold across 8K&ndash;262K on 7-lane <code>SparkModelBench</code> via optional disaggregated <code>PF128_MXF4</code> hardware NVFP4 prefill), introduces <strong>226.7 ms</strong> 50K cold-reboot NVMe <code>.asnap</code> prefix state restore (220,406 effective tok/s, 28.1&times; faster across container restarts, 100% bit-exact), adds a built-in zero-proxy <strong>Anthropic <code>/v1/messages</code> &amp; <code>/v1/messages/count_tokens</code></strong> SSE gateway for Claude Code CLI, lifts 64-stream continuous batching to <strong>2,030.1 tok/s</strong> decode (1,517.3 E2E), tightens 32K teacher-forced drift to <strong>+0.0071 &Delta;NLL</strong>, and sweeps <strong>#1</strong> across every speed and fidelity pillar on <a href="https://github.com/Enntity/sparkmodelbench" target="_blank" rel="noopener">SparkModelBench</a> (<strong>96.7 / 100.0 SparkIndex</strong>, 75.0 / 75.0 across all five speed &amp; fidelity pillars).</p>
    <p><a href="/releases/v5-9/"><strong>Read the V5.9.2 release &amp; SparkModelBench report &rarr;</strong></a> &nbsp;&middot;&nbsp; <a href="https://github.com/Aldrise/aldrise-qwen4-spark/tree/v5.9.2" target="_blank" rel="noopener">GitHub tag <code>v5.9.2</code> &rarr;</a></p>

    <hr class="section-rule">
    <div class="eyebrow-date">December 8, 2026 &middot; ALDRISE Engine Architecture Paper</div>
    <h2 style="margin-top:4px;"><a href="/releases/v5-8-5/">ALDRISE Engine V5.8.5: Breaking the 273 GB/s wall</a></h2>
    <p>Release <strong>V5.8.5</strong> of the <strong>ALDRISE Engine</strong> (<code>aldrise-qwen4-spark</code>), paired with the <strong><code>Qwen4-35B-A3B-ALDRISE-SM121</code></strong> weight &amp; drafter distribution (26.16 GiB asymmetric FP8 + 3.25-bpw Hadamard-64 QTIP + 4-bit PLE target weights and 2.70 GiB <code>Q4-DSpark-16</code> drafter) and the <strong>ALDRISE QuickGate</strong> 8-gate validation framework for NVIDIA DGX Spark (<code>sm_121a</code>) and Blackwell workstations (<code>sm_120a</code>).</p>

    <div class="table-wrap">
      <div class="table-caption"><strong>Table 1.</strong> ALDRISE Engine V5.8.5 single-Spark summary and artifact stack.</div>
      <table class="booktabs">
        <thead>
          <tr>
            <th>Component / Workload</th>
            <th>Result / Artifact</th>
            <th>Scope &amp; Verification Notes</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>ALDRISE Engine</strong> (<code>V5.8.5</code>)</td>
            <td><a href="https://github.com/Aldrise/aldrise-qwen4-spark" target="_blank" rel="noopener">github.com/Aldrise/aldrise-qwen4-spark</a></td>
            <td>Apache-2.0 C++17 / CUDA 13 runtime &amp; OpenAI SSE server (~2.5 MB)</td>
          </tr>
          <tr>
            <td><strong>Weight distribution</strong></td>
            <td><a href="https://huggingface.co/ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121" target="_blank" rel="noopener">Qwen4-35B-A3B-ALDRISE-SM121</a></td>
            <td>30.5 GiB bundle &rarr; 28.86 GiB resident weights (39.10 GiB at full 1M)</td>
          </tr>
          <tr>
            <td><strong>ALDRISE QuickGate</strong></td>
            <td><code>eval/aldrise_quickgate.py</code></td>
            <td>8/8 hardware, determinism, tool-stream &amp; abort gates in 33.7 s</td>
          </tr>
          <tr>
            <td>Cold generation (0% overlap)</td>
            <td><strong>309.4 tok/s</strong> mean (327.2 C++20, 445.4 HE+)</td>
            <td><code>Q4-DSpark-16</code> drafter; 11.3&times; stock vLLM BF16, 8.1&times; FP8+MTP-3</td>
          </tr>
          <tr>
            <td>Repository editing (high overlap)</td>
            <td><strong>1,539&ndash;1,846 tok/s</strong> (14.9&ndash;16.0 ms warm TTFT)</td>
            <td><code>Dual-SAM v2.1</code> suffix drafter at T=0.60 (0-TV w.r.t. quantized target)</td>
          </tr>
          <tr>
            <td>Long context &amp; 1M capacity</td>
            <td><strong>3,441&ndash;3,942 tok/s</strong> prefill; <strong>208&ndash;233 tok/s</strong> decode to 256K</td>
            <td>10.18 GiB 1M KV+QSA + 0.06 GiB GDN; 2,804 prefill / 122.2 decode at 1M</td>
          </tr>
          <tr>
            <td>Public evaluations (pass@1)</td>
            <td><strong>93.9%</strong> HE (87.8% HE+), <strong>88.4%</strong> MBPP, <strong>80.0%</strong> AIME 2025</td>
            <td>75.3% GPQA-Diamond (12K cap); 72.8% 2-seed mean on 81-task suite</td>
          </tr>
        </tbody>
      </table>
    </div>

    <p><a href="/releases/v5-8-5/"><strong>Read full technical report &rarr;</strong></a> &nbsp;&middot;&nbsp; <a href="/open-source/">Installation &amp; ALDRISE QuickGate verification &rarr;</a></p>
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
# Page 5: Open source (/open-source/)
# ---------------------------------------------------------------------------
OPENSOURCE_BODY = """    <h1 class="page-title">Open source</h1>
    <p class="page-deck">ALDRISE Engine, model-specific weight distributions, and ALDRISE QuickGate, released under Apache-2.0.</p>

    <div class="table-wrap">
      <div class="table-caption"><strong>Table 1.</strong> Published components for ALDRISE Engine V5.9.2.</div>
      <table class="booktabs">
        <thead>
          <tr>
            <th>Component</th>
            <th>Repository &amp; Role</th>
            <th class="num">Size</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>ALDRISE Engine</strong><br>(Release <code>V5.9.2</code>)</td>
            <td><a href="https://github.com/Aldrise/aldrise-qwen4-spark" target="_blank" rel="noopener">Aldrise/aldrise-qwen4-spark</a> (GitHub) &mdash; Standalone C++17 and CUDA 13 execution engine (10,113 tok/s 32K prefill, 226.7 ms 50K NVMe <code>.asnap</code> cold-reboot restore, 2,030.1 tok/s 64-stream decode, 309.4 tok/s cold code, #1 SparkModelBench 96.7/100), zero-PyTorch OpenAI <code>/v1/*</code> + native Anthropic <code>/v1/messages</code> SSE server, Docker build scripts, and <strong>ALDRISE QuickGate</strong> (<code>eval/aldrise_quickgate.py</code>).</td>
            <td class="num">~2.6 MB</td>
          </tr>
          <tr>
            <td><strong>Weight Distribution</strong><br><code>Qwen4-35B-A3B-ALDRISE-SM121</code></td>
            <td><a href="https://huggingface.co/ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121" target="_blank" rel="noopener">ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121</a> (Hugging Face) &mdash; Quantized Qwen4-35B-A3B target weights (26.16 GiB resident) and <code>Q4-DSpark-16</code> drafter (2.70 GiB resident) for GB10 (<code>sm_121a</code>) and Blackwell workstations (<code>sm_120a</code>).</td>
            <td class="num">30.5 GiB</td>
          </tr>
        </tbody>
      </table>
    </div>

    <h2>Run ALDRISE Engine on a DGX Spark</h2>
    <p>You need one NVIDIA DGX Spark (GB10, <code>sm_121a</code>) with room for the 2.5 GB CUDA 13 build image and the 30.5 GiB (32.4 GB) core weight distribution (plus +16.9 GiB if enabling optional <code>--with-nvfp4-prefill</code> 10K+ tok/s prefill).</p>

    <ol class="step-list">
      <li><strong>Clone the ALDRISE Engine repository.</strong>
        <pre><code>git clone https://github.com/Aldrise/aldrise-qwen4-spark.git
cd aldrise-qwen4-spark</code></pre>
      </li>
      <li><strong>Build and download.</strong> Compiles ALDRISE Engine V5.9.2 for <code>sm_121a</code> and pulls <code>Qwen4-35B-A3B-ALDRISE-SM121</code> (append <code>--with-nvfp4-prefill</code> to also pull the disaggregated 10,113 tok/s NVFP4 prefill sidecar).
        <pre><code>./scripts/setup_and_download.sh --with-nvfp4-prefill</code></pre>
      </li>
      <li><strong>Start the server.</strong> Launches the 1M-context engine (auto-enabling <code>--disagg-nvfp4-prefill</code> when present and persistent NVMe <code>.asnap</code> snapshots) with OpenAI <code>/v1/*</code> and Anthropic <code>/v1/messages</code> streaming on port 8014.
        <pre><code>./scripts/serve_tp1.sh</code></pre>
      </li>
      <li><strong>Validate with ALDRISE QuickGate (or connect Claude Code CLI).</strong> QuickGate runs 8 hardware, determinism, streaming, and abort gates in ~38 seconds; Claude Code connects directly with zero proxy.
        <pre><code>python3 eval/aldrise_quickgate.py --url http://127.0.0.1:8014 --quick
ANTHROPIC_BASE_URL=http://127.0.0.1:8014 ANTHROPIC_API_KEY=aldrise claude --model qwen4-35b-a3b</code></pre>
      </li>
    </ol>

    <h2>Optional modes</h2>
    <p>The unified ALDRISE Engine binary carries optional gears for disaggregated 10K+ prefill, cold-reboot NVMe snapshots, recurrent depth, 2-bit high-density batching, and dual-Spark RoCE scale-out.</p>

    <div class="table-wrap">
      <div class="table-caption"><strong>Table 2.</strong> Optional gears and when to use them.</div>
      <table class="booktabs">
        <thead>
          <tr>
            <th>Flag</th>
            <th>What it does</th>
            <th>Use it when</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><code>--disagg-nvfp4-prefill</code></td>
            <td>Routes large prefill chunks (<code>M &ge; 3,072</code>) through hardware block-scaled <code>PF128_MXF4</code> NVFP4 MoE (10,112.5 tok/s 32K prefill; 45.80 GiB weights / 56.04 GiB @ 1M) while keeping decode &amp; short turns on 3.25-bpw QTIP.</td>
            <td>You want 10,000+ tok/s long-context prefill on a 128 GB Spark (auto-enabled by <code>serve_tp1.sh</code> when <code>nvfp4_prefill</code> is downloaded).</td>
          </tr>
          <tr>
            <td><code>--snap-dir PATH</code></td>
            <td>Persists synchronized GDN + FP8 KV + NVFP4 QSA prefix checkpoints (<code>.asnap</code>) to NVMe, restoring 50K tokens in 226.7 ms across container restarts (100% bit-exact).</td>
            <td>You serve persistent repositories, system prompts, or Claude Code / OpenAI coding agents across restarts.</td>
          </tr>
          <tr>
            <td><code>--loop-t3</code></td>
            <td>Loops layers 12&ndash;27 three times for 72 effective layers. Competitive algorithms rise from 63.9% to 72.2% at 130.0 tok/s.</td>
            <td>Thinking is enabled. It pairs with 4.25-bit NVFP4 experts automatically.</td>
          </tr>
          <tr>
            <td><code>--track-b2</code></td>
            <td>2.01-bit QAT-folded experts in 21.53 GiB, reaching 2,416.9 tok/s across 64 users.</td>
            <td>You are serving many users and can accept lower strict algorithmic accuracy (37.0% on our 81-task suite).</td>
          </tr>
          <tr>
            <td><code>--tp 2</code></td>
            <td>Splits the model across two Sparks over 200G ConnectX-7 RoCE, reaching a 422.4 tok/s coding mean.</td>
            <td>You have two Sparks linked directly.</td>
          </tr>
        </tbody>
      </table>
    </div>

    <h2>Cite this work</h2>
    <pre><code>@misc{aldrise2026spark,
  title  = {ALDRISE Engine V5.8.5: Breaking the 273 GB/s Wall for
            Qwen4-35B-A3B on One NVIDIA DGX Spark},
  author = {{ALDRISE}},
  year   = {2026},
  month  = dec,
  note   = {Technical report, ALDRISE Engine V5.8.5},
  url    = {https://aldrise.com/releases/v5-8-5/}
}</code></pre>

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
        <p>ALDRISE is an independent research company working on one question: how much capable AI can run on hardware that a person or a small team can own?</p>
        <p>Today that means building the <strong>ALDRISE Engine</strong>—making frontier open models fast on a single NVIDIA DGX Spark, measured on executable coding and reasoning tests. We release the ALDRISE Engine, model-specific weight distributions, and <strong>ALDRISE QuickGate</strong> so anyone with the same hardware can check the numbers.</p>
      </div>
      <div>
        <p><strong>Report speed with accuracy.</strong> A throughput figure means little without the quality and protocol it was measured at, so we publish all three from the same build.</p>
        <p><strong>Publish what failed.</strong> Every release lists the optimizations we tried and rejected, and the tests that caught them.</p>
        <p><strong>Open by default.</strong> Engine source, weight distributions, and ALDRISE QuickGate ship under Apache-2.0.</p>
        <p><strong>Reproducible on your desk.</strong> One clone and three scripts take a DGX Spark to a running ALDRISE Engine server and a QuickGate result.</p>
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
    <p>Return to <a href="/">Home</a>, read <a href="/releases/v5-9/">ALDRISE Engine V5.9.2 (#1 SparkModelBench 96.7/100 &middot; 10,113 tok/s prefill)</a>, <a href="/releases/v5-8-5/">ALDRISE Engine V5.8.5: Breaking the 273 GB/s wall</a>, or view our <a href="/open-source/">Open source</a> artifacts.</p>
"""

PAGES = [
    ("index.html",                "",            "ALDRISE — Aldridge Research in Intelligent Systems Engineering", "ALDRISE Engine V5.9.2 sweeps #1 on SparkModelBench (96.7/100), crosses 10,113 tok/s 32K cold prefill, restores 50K tokens from NVMe in 226.7 ms across cold restarts, ships a native Anthropic /v1/messages endpoint, and serves Qwen4-35B-A3B at 309 tok/s cold code, 1,847 tok/s repo edits, and 2,030 tok/s across 64 streams on one NVIDIA DGX Spark.", "/", "page-wrap", False, HOME_BODY),
    ("research/index.html",       "research",    "Research — ALDRISE", "How we work, what we measure, and what we threw away. ALDRISE Engine bare-metal inference, quantization, and exact speculative decoding on NVIDIA DGX Spark.", "/research/", "page-wrap", False, RESEARCH_BODY),
    ("releases/index.html",       "releases",    "Releases — ALDRISE", "ALDRISE Engine releases, model-specific weight distributions, and technical reports.", "/releases/", "page-wrap", False, RELEASES_BODY),
    ("releases/v5-9/index.html",  "releases",    "ALDRISE Engine V5.9.2: #1 on SparkModelBench (96.7/100), 10,113 tok/s 32K Prefill, 226.7 ms NVMe Cold-Reboot Restore & Native Anthropic API — ALDRISE", "ALDRISE Engine V5.9.2 achieves 96.7/100 (#1) on SparkModelBench with 75.0/75.0 speed & fidelity, 10,112.5 tok/s 32K cold prefill, 226.7 ms 50K cold-reboot NVMe .asnap restore, built-in Anthropic /v1/messages SSE, 2,030.1 tok/s 64-stream serving, +0.0071 32K delta-NLL, and 309.4 tok/s cold code on one NVIDIA DGX Spark.", "/releases/v5-9/", "article-wrap", True, REPORT_V59_BODY),
    ("releases/v5-8-5/index.html","releases",    "ALDRISE Engine V5.8.5: Breaking the 273 GB/s wall — ALDRISE", "309 tok/s cold code, 1,846 tok/s repository edits, and a native 1M-token context pool for Qwen4-35B-A3B in 39.10 GiB on one NVIDIA DGX Spark.", "/releases/v5-8-5/", "article-wrap", True, REPORT_V585_BODY),
    ("open-source/index.html",    "open-source", "Open source — ALDRISE", "Apache-2.0 ALDRISE Engine V5.9.2, 30.5 GiB Qwen4-35B-A3B-ALDRISE-SM121 weight distribution, native OpenAI + Anthropic SSE server, and ALDRISE QuickGate validation framework.", "/open-source/", "article-wrap", False, OPENSOURCE_BODY),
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
