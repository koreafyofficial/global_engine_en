# Global Engine EN (`global_engine_en`)

Independent **North America & Global English OSMU (One Source Multi-Use)** monetization engine — strictly isolated from domestic Korean projects (`us_alpha_screener`, `blog_engine_v2`).

- **Track A (US Stocks & Quant):** Institutional-style US equity analysis + P/E & DCA calculators → monetized via **TradingView / Seeking Alpha / Koyfin** affiliates + **Amazon US** investing books.
- **Track B (Tech & Mini PC Value):** Hardware spec-per-dollar breakdowns (USD `$` / `lbs`) + interactive comparison calculator → monetized via **Amazon Associates US (`amazon.com`)**.
- **1 Source → 3 Global Channels:**
  1. `docs/` — $0/month **GitHub Pages** static hub (SEO HTML + embedded standalone calculators)
  2. `outputs/<YYYY-MM-DD>_en/medium_reddit/` — **Medium** & **Reddit** (`r/stocks`, `r/ValueInvesting`, `r/MiniPCs`, `r/macbookair`)
  3. `outputs/<YYYY-MM-DD>_en/x_threads/` — **X (Twitter)** cashtag (`$MSCI`, `$NVDA`) & hardware comparison threads

---

## Directory Structure

```text
C:\Projects\global_engine_en\
├── .claude/skills/global-osmu-generator/SKILL.md   # Native US finance/tech writing & FTC/NFA compliance rules
├── widgets_en/                                     # Canonical standalone English calculators (zero CDN)
│   ├── dca_profit_calc_en.html                     # Stock DCA & Target Return Calculator ($ USD)
│   ├── valuation_sim_en.html                       # P/E & EPS Fair Value Simulator ($ USD)
│   └── it_value_calc_en.html                       # Laptop & Mini PC Price-to-Performance Calculator ($ USD / lbs)
├── docs/                                           # GitHub Pages publishing root
│   ├── index.html                                  # Main portal
│   ├── widgets/                                    # Mirrored calculators for direct web links
│   └── posts/                                      # Full English HTML articles with embedded calculators
│       ├── msci-valuation-analysis.html
│       └── m5-macbook-air-vs-ryzen-mini-pc.html
└── outputs/
    └── 2026-11-30_en/
        ├── medium_reddit/                          # Ready-to-paste Medium & Reddit markdown drafts
        └── x_threads/                              # Ready-to-post X (Twitter) threads (<=280 chars/tweet)
```

---

## 1-Minute GitHub Pages Deployment Guide ($0 Server Cost)

1. **Create a new public GitHub repository** (e.g., `global-quant-value-desk` or `global_engine_en`).
2. **Swap your affiliate IDs and GitHub Pages base URL** in `docs/posts/*.html` and `outputs/` (search for `YOUR_AMAZON_US_TAG-20`, `YOUR_TRADINGVIEW_AFF_ID`, `quant-value-desk`).
3. **Push from `C:\Projects\global_engine_en`:**
   ```powershell
   cd C:\Projects\global_engine_en
   git add .
   git commit -m "Launch Global Engine EN v1"
   git branch -M main
   git remote add origin https://github.com/quant-value-desk/global_engine_en.git
   git push -u origin main
   ```
4. **Enable GitHub Pages:**
   - Open your repo on GitHub → **Settings** → **Pages**
   - Under **Build and deployment → Source**, choose **Deploy from a branch**
   - Select Branch: `main` and Folder: **`/docs`** → click **Save**
5. Within 60 seconds, your live global site is online at:
   `https://quant-value-desk.github.io/global_engine_en/`

---

## Amazon Associates US & Payoneer Payout Manual (For Non-US Residents)

### Step 1: Open a Payoneer USD Receiving Account (Before Amazon Signup)
1. Sign up at [payoneer.com](https://www.payoneer.com/) with your legal name (must match your Korean passport & bank account).
2. Complete ID verification and activate **Global Payment Service → USD Receiving Account** (provides a US Bank Name, 9-digit Routing/ABA number, and Checking Account number).
3. Link your local Korean bank account inside Payoneer for KRW/USD withdrawal when ready.

### Step 2: Register for Amazon Associates US (`affiliate-program.amazon.com`)
1. Deploy your GitHub Pages site (`docs/`) **first** so you have a live URL with original English content (at least 3–5 articles recommended before applying).
2. Apply at `https://affiliate-program.amazon.com/` using your GitHub Pages URL.
3. **Important 180-Day Qualification Rule:** You must generate **3 qualifying sales within 180 days** (self-purchases and family/friend test orders do not count) for Amazon to complete final human review of your site.
4. **Mandatory FTC Compliance:** Every page containing Amazon links must visibly include the exact statutory phrase:
   > `As an Amazon Associate, I earn from qualifying purchases.`
   *(Already pre-built into all Track A & Track B templates in this repo.)*

### Step 3: Tax Interview (W-8BEN) & Direct Deposit Setup
1. Inside Amazon Associates Central → **Account Settings → Change Payment Method**:
   - Select **Pay me by direct deposit (US Bank)** and enter your **Payoneer USD Routing & Account numbers** (zero wire fee, $10 minimum payout threshold).
2. Inside **Tax Information Interview**:
   - Select **Non-U.S. Person (Individual)** → complete **Form W-8BEN**.
   - Claim the **US–Korea Tax Treaty** benefit using your Korean TIN (Resident Registration Number / Taxpayer ID) to reduce US withholding tax on qualifying royalty/service categories where applicable.

### Step 4: High-Commission SaaS Finance Affiliates (Track A)
- **TradingView Affiliate Program:** Apply via PartnerStack / TradingView Affiliates (typically 30% recurring commission on paid plans).
- **Seeking Alpha Affiliate Program:** Apply via Impact.com (high CPA per Premium trial/subscription).
- **Koyfin Partner Program:** Apply via Koyfin Partners (recurring revenue share on Pro tiers).

---

## Safety & Isolation Rules
- **NEVER** modify files in `C:\Projects\us_alpha_screener` or `C:\Projects\blog_engine_v2`.
- Always read upstream data strictly read-only and save all generated English assets inside `C:\Projects\global_engine_en`.
