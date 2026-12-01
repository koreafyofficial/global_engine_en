---
name: global-osmu-generator
description: Generates native US/Global English OSMU (One Source Multi-Use) monetization packs from read-only Korean/US source datasets across Track A (US Equities & Quant Valuation) and Track B (Tech Hardware & Mini PC Value) for GitHub Pages, Medium, Reddit, and X (Twitter).
---

# Global OSMU Content Generator (`global_engine_en`)

## 1. Mission & Strict Safety Boundary
- **Project Root:** `C:\Projects\global_engine_en`
- **Read-Only Upstream Data Sources (NEVER MODIFY):**
  - `C:\Projects\us_alpha_screener` (Track A: US equities financial data, technical setups, earnings schedules)
  - `C:\Projects\blog_engine_v2` (Track B: Hardware specs, pricing benchmarks, comparison tables)
- **Strict Isolation Rule:** Never write, edit, or overwrite any file outside `C:\Projects\global_engine_en`. All generated web pages, widgets, markdown articles, and social threads stay inside `global_engine_en`.

---

## 2. Two Core Content Tracks & Monetization Architecture

### Track A — US Equities & Quant Valuation (`Alpha & Value Desk`)
- **Voice & Persona:** Institutional-grade Wall Street equity research analyst meets disciplined systematic trader. Sharp, concise, data-first, zero hype, zero retail-guru cliches.
- **Terminology Standard:**
  - Always use native US financial phrasing: `P/E` (never `PER`), `Forward P/E`, `P/S` (never `PSR`), `P/B`, `TTM`, `YoY`, `QoQ`, `FCF`, `Gross Margin`, `Operating Margin`, `20-day SMA`, `50-day SMA`, `200-day SMA`, `VWAP`, `ORB (Opening Range Breakout)`, `AUM`, `BPS`.
  - Currency & Units: Always USD (`$637.41`, `$45.57B`, `$892.0M`). Never include KRW exchange rates or Korean capital gains tax rules unless writing a specialized FX article.
  - Tax reference (when applicable in calculators): US Federal Capital Gains Tax rates (`0% / 15% / 20%` Long-Term vs. Short-Term Ordinary Income bracket estimate) as optional educational reference only.
- **Primary Revenue Channels:**
  - Charting & Quant Affiliate Partners: **TradingView**, **Seeking Alpha**, **Koyfin**
  - Amazon Associates US (`amazon.com`): Classic investing & quant finance books (e.g., *The Intelligent Investor*, *Security Analysis*, *Quality Investing*, *How to Make Money in Stocks*).
- **Mandatory Legal Disclaimer (MUST appear at top or bottom of every Track A output):**
  > **Disclaimer — Not Financial Advice (NFA):** This analysis is provided strictly for informational and educational purposes only and does not constitute investment advice, a solicitation, or a recommendation to buy or sell any security. Past performance is not indicative of future results. Always conduct your own due diligence and consult a licensed financial advisor before making investment decisions.

### Track B — Tech Hardware, Laptops & Mini PC Value (`Hardware Value Desk`)
- **Voice & Persona:** Analytical North American hardware reviewer (think Wirecutter meets Notebookcheck & ServeTheHome). Focused on real-world developer/productivity workflows, thermals, RAM/SSD upgradeability, port I/O, acoustic profile, and price-to-performance ratios.
- **Terminology Standard:**
  - Units: Always USD (`$999`, `$1,299`) and imperial weight (`lbs`, e.g., `2.71 lbs`) with optional metric in parentheses (`1.23 kg`) for international readers.
  - Localization: Replace Korean-specific references (HWP, Korean banking HTS, customs VAT/배대지, Coupang Rocket Delivery) with US/Global equivalents (Windows enterprise Excel macros, WSL2/Docker containers, Prime 2-day shipping, Black Friday / Cyber Monday US retail deals, AppleCare+ vs. Mini PC warranty).
- **Primary Revenue Channel:**
  - **Amazon Associates US (`amazon.com`)** product comparison tables & contextual buttons (`rel="noopener sponsored"`).
- **Mandatory FTC Affiliate Disclosure (MUST appear visibly BEFORE the first affiliate link on every Track B output and any Track A output containing Amazon links):**
  > **Affiliate Disclosure:** As an Amazon Associate, I earn from qualifying purchases. Some links in this article are affiliate links, meaning we may earn a small commission at no extra cost to you if you purchase through them.

---

## 3. Native English Style & Anti-AI-Slop Rules
1. **Bottom Line Up Front (BLUF):** Lead every web article and Medium post with a crisp 30-second Executive Summary box optimized for Google AI Overviews (GEO) and Featured Snippets.
2. **No Translationese:** Never literally translate Korean idioms (`역대급`, `압도적`, `강제 급나누기`, `물타기`). Use natural English equivalents (`record-low Black Friday discount`, `Apple's notorious RAM/SSD upgrade tax`, `averaging down / DCA`).
3. **Avoid Cliché AI Fillers:** Ban words/phrases like *"In today's fast-paced world"*, *"delve into"*, *"game-changer"*, *"unleash"*, *"revolutionize"*, *"tapestry"*, *"it's important to note that"*.
4. **Data Density:** Every major claim must cite a concrete figure (dollar price, weight in lbs, margin %, revenue growth %, P/E multiple, or benchmark ratio).
5. **Zero External Dependencies in Web Assets:** All HTML articles and interactive widgets in `docs/` and `widgets_en/` must run 100% standalone using pure vanilla HTML/CSS/JS with zero external CDNs or third-party scripts.

---

## 4. 1-Source → 3-Channel Output Specification

For every topic run (`YYYY-MM-DD_en`), generate the following 3 channel deliverables:

### Channel 1: GitHub Pages Static Web (`docs/posts/<slug>.html`)
- Complete semantic HTML5 document (`<meta name="description">`, Open Graph tags, JSON-LD `Article` + `FAQPage` schema).
- Top navigation back to `../index.html` and interactive tools.
- Embedded standalone English interactive calculator (`valuation_sim_en.html`, `dca_profit_calc_en.html`, or `it_value_calc_en.html`) pre-populated with the article's real numbers!
- Comparison / financial summary tables + Amazon US / SaaS affiliate cards clearly tagged with `<!-- AFFILIATE_LINK: ... -->` comments.
- Mandatory FTC Disclosure & NFA Disclaimer.

### Channel 2: Medium & Reddit (`outputs/<YYYY-MM-DD>_en/medium_reddit/`)
- **Medium (`*_medium.md`):** Editorial storytelling hook, scannable subheadings, data tables (formatted cleanly for Medium import), CTA linking to the interactive calculator on GitHub Pages, FTC/NFA footer.
- **Reddit (`*_reddit.md`):** Tailored for target subreddits (`r/stocks`, `r/ValueInvesting`, `r/MiniPCs`, `r/macbookair`).
  - **Reddit Anti-Spam Rule:** NEVER drop raw affiliate links inside Reddit posts. Lead with genuine DD (Due Diligence) or unbiased spec math, include a clean Markdown comparison table, invite community critique, and optionally place a single non-spammy link to the free interactive calculator tool at the bottom (noting it's a free no-signup web tool).

### Channel 3: X / Twitter Thread (`outputs/<YYYY-MM-DD>_en/x_threads/`)
- 6–8 punchy tweets (each strictly ≤ 280 characters).
- Tweet 1: High-signal data hook with cashtags (`$MSCI`, `$NVDA`, `$AAPL`) or hardware price shock (`$999 vs $749`), zero external links in Tweet 1 to protect algorithmic reach.
- Tweets 2–6: Scannable bullets, exact numbers, bear/bull risks or workflow verdicts.
- Final Tweet: Link to the full GitHub Pages deep dive + free interactive calculator, plus concise disclosure (`Not financial advice.` / `Contains Amazon affiliate links.`).

---

## 5. Pre-Publish Quality Checklist
- [ ] All files saved strictly inside `C:\Projects\global_engine_en`?
- [ ] Zero KRW / Korean characters remaining in public English assets?
- [ ] Mandatory FTC phrase (`As an Amazon Associate, I earn from qualifying purchases.`) included above affiliate links?
- [ ] Mandatory `Not Financial Advice` disclaimer included on all Track A outputs?
- [ ] All embedded JS calculators verified syntax-clean and functioning with USD `$` / `lbs` units and Copy Result + Share Link buttons?
- [ ] Every affiliate placeholder clearly marked for 1-minute user swap?

---

## 6. Mandatory Flagship Visual, Industry Depth & Zero-Fabrication Standard (v2.0)

Every new article published to **GitHub Pages, Medium, and Dev.to** MUST follow this verified multi-media benchmark standard (derived from live Dec 2026 platform audits):

### A. Strict Factual Integrity (Zero Fabrication / Zero Exaggeration)
- **NEVER fabricate numbers, fake consensus percentages, or seeded poll baselines.** Interactive GitHub Pages widgets must be honest calculators or strategy/workflow self-checks (no invented crowd vote counts).
- **NEVER hype or guarantee returns.** Every stock thesis must include verified filing figures AND concrete bear-case / macro / regulatory risks.
- **Live Affiliate Tags:** Always use verified live IDs (`tag=quantvaluedes-20` for Amazon US, `utm_source=partner_link&aff_id=1176457` for TradingView) unless updated.

### B. Required 4-Part Visual & Engagement Kit per Article
1. **Bespoke Subject-Specific Hero Thumbnail (`docs/assets/comics/`):**
   - Never use dense multi-panel data charts as the #1 Medium feed thumbnail (they shrink into unreadable bars).
   - Always generate a **subject-specific editorial cartoon (Track A)** or **modern anime/webtoon illustration (Track B)** with **ZERO AI-rendered text** (e.g., GLP-1 pen + oral pill for `$LLY`, global index tollbooth for `$MSCI`, floating asset-light house for `$ABNB`).
2. **Institutional 2-Panel Real-Data PNG Chart (`scripts/generate_charts.py` → `docs/assets/charts/`):**
   - Rendered via Python `matplotlib` (`text.parse_math = False`) with 100% verified filing/spec numbers, embedded **inside** the article body (never illegible).
3. **Auto-Playing Animated Demo GIF (`scripts/generate_gifs.py` → `docs/assets/gifs/`):**
   - Smooth 3–9 frame looping GIF (~60–150 KB) illustrating live P/E sensitivity sweeps, wattage throttling, or price-per-GB math so readers stop scrolling and click the interactive calculator.
4. **Real 4-Panel English Webtoon (`scripts/build_webtoons.py` → `docs/assets/webtoons/`):**
   - Clean 2×2 text-free cel-shaded comic art grid + Python `PIL` crisp white caption bars (100% typo-free, anatomically verified via `read_file` before publishing, branded footer watermark).

### C. Platform-Specific Optimization Rules
- **Medium (`@eotteokhedeun`, targeting `ILLUMINATION` & `Investor's Handbook`):**
  - **Title + Curiosity-Gap Subtitle (`H4`):** Always pair a paradox/contrast title with a punchy subtitle right below it.
  - **Feed Preview Hygiene:** Never place `Affiliate Disclosure` or `NFA Disclaimer` as the very first paragraph under the title (it ruins the Medium feed card preview). Keep full FTC/NFA compliance cleanly placed right above the outbound affiliate links / financial tables.
  - **Industry & Competitive Moat Depth:** Every Track A stock post MUST include a verified industry/competitor breakdown (market share, pipeline/moat vs. named rivals, and structural risks) targeting Medium's **5–6 min read (~1,000–1,400 words)** sweet spot.
  - **Bottom Engagement Hook:** End every Medium story with a punchy 1-line **Reader Comment Poll** (A/B/C) to drive Responses.
- **Dev.to (`@quantvaluedesk`, Basic Markdown Mode):**
  - Always use YAML front matter with live GitHub Pages HTTPS `cover_image:`, `canonical_url:`, and max 4 high-reach tags (`#showdev`, `#macos`, `#javascript`, `#hardware`, `#homelab`).
  - Lead Sentence 1 with lived engineering/workflow friction; place FTC disclosure directly above the Amazon US comparison section; embed live HTTPS charts, GIFs, and 4-panel webtoons inline.
- **GitHub Pages (`docs/posts/`):**
  - Embed the full visual kit + standalone zero-CDN calculator + honest interactive Strategy/Workflow Check (zero fake votes) + `og:image` / `JSON-LD FAQPage` schema, and verify HTTP 200 after pushing.
