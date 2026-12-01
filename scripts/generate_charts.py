import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT_DIR = r"C:\Projects\global_engine_en\docs\assets\charts"
os.makedirs(OUT_DIR, exist_ok=True)

NAVY = "#0f172a"
PANEL = "#1e293b"
GOLD = "#d4af56"
CYAN = "#38bdf8"
GREEN = "#10b981"
RED = "#ef4444"
SLATE = "#94a3b8"
WHITE = "#f8fafc"
GRID = "#334155"

plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial", "Segoe UI"]
plt.rcParams["axes.edgecolor"] = GRID
plt.rcParams["axes.linewidth"] = 0.8
plt.rcParams["text.parse_math"] = False


def style_ax(ax):
    ax.set_facecolor(PANEL)
    ax.tick_params(colors=SLATE, labelsize=10)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(GRID)
    ax.spines["bottom"].set_color(GRID)
    ax.yaxis.grid(True, color=GRID, linestyle="--", alpha=0.5, zorder=0)
    ax.set_axisbelow(True)


def add_header_footer(fig, title, subtitle, footer):
    fig.patch.set_facecolor(NAVY)
    fig.text(0.04, 0.94, "GLOBAL QUANT & VALUE DESK", color=GOLD, fontsize=10, fontweight="bold")
    fig.text(0.04, 0.885, title, color=WHITE, fontsize=17, fontweight="bold")
    fig.text(0.04, 0.84, subtitle, color=SLATE, fontsize=10.5)
    fig.text(0.04, 0.025, footer, color=SLATE, fontsize=8.5)
    fig.text(0.96, 0.025, "quant-value-desk.github.io/global_engine_en", color=GOLD, fontsize=8.5, ha="right", fontweight="bold")


# 1. Airbnb ($ABNB) 5-Quarter Revenue/Net Income + Bear/Base/Bull Valuation Chart
def make_abnb():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 6.8), dpi=160)
    fig.subplots_adjust(left=0.06, right=0.96, top=0.76, bottom=0.14, wspace=0.26)

    # Panel 1: 5-Quarter Revenue & Net Income
    quarters = ["25 Q3", "25 Q4", "26 Q1", "26 Q2", "26 Q3"]
    rev = [4.09, 2.78, 2.68, 3.61, 4.87]
    ni = [1.37, 0.34, 0.16, 0.82, 1.89]
    x = np.arange(len(quarters))
    w = 0.36
    style_ax(ax1)
    b1 = ax1.bar(x - w/2, rev, w, label="Revenue ($B)", color=CYAN, zorder=3)
    b2 = ax1.bar(x + w/2, ni, w, label="Net Income ($B)", color=GOLD, zorder=3)
    ax1.set_xticks(x)
    ax1.set_xticklabels(quarters, color=WHITE, fontweight="bold")
    ax1.set_ylabel("USD Billions ($B)", color=SLATE, fontsize=10)
    ax1.set_ylim(0, 5.8)
    ax1.set_title("5-Quarter Revenue (+18.9% YoY) & Net Income (+37.6%)", color=WHITE, fontsize=11.5, fontweight="bold", pad=12)
    for bar in b1:
        h = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2, h + 0.1, f"${h:.2f}B", ha="center", va="bottom", color=CYAN, fontsize=8.5, fontweight="bold")
    for bar in b2:
        h = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2, h + 0.1, f"${h:.2f}B", ha="center", va="bottom", color=GOLD, fontsize=8.5, fontweight="bold")
    ax1.legend(facecolor=NAVY, edgecolor=GRID, labelcolor=WHITE, fontsize=9, loc="upper left")

    # Panel 2: Bear / Base / Bull Forward P/E Fair Value ($6.35 implied fwd EPS)
    scenarios = ["Bear\n(22.4x P/E)", "Current\n(28.2x P/E)", "Base\n(28.0x P/E)", "Bull\n(33.6x P/E)"]
    prices = [142.24, 179.16, 177.80, 213.36]
    colors = [RED, SLATE, CYAN, GREEN]
    style_ax(ax2)
    bars = ax2.bar(scenarios, prices, width=0.52, color=colors, zorder=3)
    ax2.axhline(179.16, color=GOLD, linestyle="--", linewidth=1.2, alpha=0.85, zorder=2)
    ax2.set_ylim(0, 255)
    ax2.set_ylabel("Implied Share Price ($)", color=SLATE, fontsize=10)
    ax2.set_xticklabels(scenarios, color=WHITE, fontweight="bold", fontsize=9.5)
    ax2.set_title("Valuation Scenarios (Fwd EPS ~$6.35 | Net Cash $10.08B)", color=WHITE, fontsize=11.5, fontweight="bold", pad=12)
    labels = ["-20.6%", "Close", "-0.8%", "+19.1%"]
    for bar, lbl in zip(bars, labels):
        h = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2, h + 5, f"${h:.2f}\n({lbl})", ha="center", va="bottom", color=WHITE, fontsize=9, fontweight="bold")

    add_header_footer(
        fig,
        "Airbnb ($ABNB): Software-Grade 86.6% Gross Margin & Valuation Range",
        "Nov 27, 2026 Close: $179.16  |  Market Cap: $106.91B  |  Net Cash: $10.08B  |  ROE: 35.8%  |  Inst. Own: 92.3%",
        "Source: Company filings & market snapshot (Nov 27, 2026). Educational research only — Not Financial Advice (NFA)."
    )
    out = os.path.join(OUT_DIR, "chart_abnb_margins_valuation.png")
    fig.savefig(out, dpi=160)
    plt.close(fig)
    print("WROTE:", out)


# 2. Ceribell ($CBLL) AI MedTech 89.8% Gross Margin + Forward P/S Band
def make_cbll():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 6.8), dpi=160)
    fig.subplots_adjust(left=0.06, right=0.96, top=0.76, bottom=0.14, wspace=0.26)

    # Panel 1: Key Fundamental Pillars (%)
    metrics = ["Institutional\nOwnership", "Gross\nMargin", "Q3 YoY\nRev Growth", "Insider\nOwnership"]
    vals = [90.6, 89.8, 29.9, 11.7]
    cols = [CYAN, GOLD, GREEN, "#a78bfa"]
    style_ax(ax1)
    bars = ax1.bar(metrics, vals, width=0.52, color=cols, zorder=3)
    ax1.set_ylim(0, 108)
    ax1.set_ylabel("Percentage (%)", color=SLATE, fontsize=10)
    ax1.set_xticklabels(metrics, color=WHITE, fontweight="bold", fontsize=9.5)
    ax1.set_title("Core Quality & Ownership Profile (Q3 Rev: $29.34M)", color=WHITE, fontsize=11.5, fontweight="bold", pad=12)
    for bar in bars:
        h = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2, h + 2.5, f"{h:.1f}%", ha="center", va="bottom", color=WHITE, fontsize=10, fontweight="bold")

    # Panel 2: Forward P/S Valuation Band ($145M NTM Rev / 38.9M shares = $3.73 rev/sh)
    rps = 145.0 / 38.9
    sc = ["Bear\n(6.8x P/S)", "Close\n(10.5x TTM)", "Base\n(9.0x P/S)", "Bull\n(11.3x P/S)"]
    px = [rps * 6.75, 29.29, rps * 9.0, rps * 11.25]
    c2 = [RED, SLATE, CYAN, GREEN]
    style_ax(ax2)
    b2 = ax2.bar(sc, px, width=0.52, color=c2, zorder=3)
    ax2.axhline(29.29, color=GOLD, linestyle="--", linewidth=1.2, alpha=0.85, zorder=2)
    ax2.set_ylim(0, 52)
    ax2.set_ylabel("Implied Share Price ($)", color=SLATE, fontsize=10)
    ax2.set_xticklabels(sc, color=WHITE, fontweight="bold", fontsize=9.5)
    ax2.set_title("NTM Revenue ($145M) P/S Multiple Sensitivity", color=WHITE, fontsize=11.5, fontweight="bold", pad=12)
    for bar, p in zip(b2, px):
        pct = ((p - 29.29) / 29.29) * 100
        tag = "Close" if abs(pct) < 0.1 else f"{pct:+.1f}%"
        ax2.text(bar.get_x() + bar.get_width()/2, p + 1.2, f"${p:.2f}\n({tag})", ha="center", va="bottom", color=WHITE, fontsize=9, fontweight="bold", bbox=dict(facecolor=PANEL, edgecolor="none", pad=1.8, alpha=0.92), zorder=5)

    add_header_footer(
        fig,
        "Ceribell ($CBLL): 89.8% Gross Margin AI MedTech 60-Day High Breakout",
        "Nov 23, 2026 Close: $29.29 (+1.8x Vol)  |  Market Cap: $1.14B  |  OpInc: -$20.55M (Scaling Phase)  |  XLV > 50-SMA",
        "Source: Company filings & market snapshot (Nov 23, 2026). Educational research only — Not Financial Advice (NFA)."
    )
    out = os.path.join(OUT_DIR, "chart_cbll_medtech_breakout.png")
    fig.savefig(out, dpi=160)
    plt.close(fig)
    print("WROTE:", out)


# 3. EcoFlow DELTA 2 (1,024Wh) Rated vs Real 120V AC Runtime Bar Chart
def make_ecoflow():
    fig, ax = plt.subplots(figsize=(13, 6.8), dpi=160)
    fig.subplots_adjust(left=0.25, right=0.92, top=0.76, bottom=0.14)
    style_ax(ax)
    ax.yaxis.grid(False)
    ax.xaxis.grid(True, color=GRID, linestyle="--", alpha=0.5, zorder=0)

    loads = [
        "Space Heater — Low\n(400W AC)",
        "Kitchen Fridge — Avg\n(150W AC)",
        "Home Office Desk\n(120W: Laptop+27\"+Wi-Fi)",
        "CPAP / 12V Cooler\n(45W DC/AC)",
        "Wi-Fi Router + Modem\n(25W DC / USB-C)"
    ]
    rated_hrs = [1024/400, 1024/150, 1024/120, 1024/45, 1024/25]
    real_hrs = [840/400, 840/150, 840/120, 840/45, 920/25]  # DC ~90% eff for router

    y = np.arange(len(loads))
    h = 0.35
    b_spec = ax.barh(y + h/2, rated_hrs, h, label="Naive Spec Math (1,024Wh / W)", color="#475569", zorder=3)
    b_real = ax.barh(y - h/2, real_hrs, h, label="Real Usable Runtime (~840Wh AC / 920Wh DC)", color=CYAN, zorder=3)

    # Highlight danger/sweet-spot bar colors while keeping legend swatch cyan
    from matplotlib.patches import Patch
    b_real[0].set_color(RED)
    b_real[2].set_color(GOLD)
    b_real[4].set_color(GREEN)

    ax.set_yticks(y)
    ax.set_yticklabels(loads, color=WHITE, fontweight="bold", fontsize=10)
    ax.set_xlabel("Continuous Runtime (Hours)", color=SLATE, fontsize=10.5)
    ax.set_xlim(0, 48)
    for bar in b_real:
        w = bar.get_width()
        ax.text(w + 0.6, bar.get_y() + bar.get_height()/2, f"{w:.1f} hrs (Real)", va="center", color=WHITE, fontsize=9.5, fontweight="bold")
    for bar in b_spec:
        w = bar.get_width()
        ax.text(w + 0.6, bar.get_y() + bar.get_height()/2, f"{w:.1f} hrs (Spec)", va="center", color=SLATE, fontsize=8.5)

    handles = [
        Patch(facecolor="#475569", label="Naive Spec Math (1,024Wh / W)"),
        Patch(facecolor=CYAN, label="Real Usable Runtime (~840Wh AC / 920Wh DC)"),
        Patch(facecolor=GOLD, label="Home Office Sweet Spot (7.0 hrs)"),
        Patch(facecolor=RED, label="High-Draw Heating Limit (2.1 hrs)"),
    ]
    ax.legend(handles=handles, facecolor=NAVY, edgecolor=GRID, labelcolor=WHITE, fontsize=9, loc="lower right")
    add_header_footer(
        fig,
        "EcoFlow DELTA 2 (1,024Wh): Spec-Sheet Myth vs. Real 120V AC Runtime",
        "120V Inverter Conversion (~82% Eff.) Trims Usable Capacity to ~840Wh  |  Use DC / 100W USB-C to Avoid 15-25W AC Idle Drain",
        "Test Model: 1,024Wh LiFePO4 (3,000+ cycles, 27 lbs, 1,800W AC). Cold weather (~32F) reduces runtime an additional ~15%."
    )
    out = os.path.join(OUT_DIR, "chart_ecoflow_real_runtime.png")
    fig.savefig(out, dpi=160)
    plt.close(fig)
    print("WROTE:", out)


# 4. US High-Margin Stock Compounders Matrix ($LLY, $MSCI, $ABNB, $CBLL, $ZETA)
def make_compounders():
    fig, ax = plt.subplots(figsize=(13, 6.8), dpi=160)
    fig.subplots_adjust(left=0.08, right=0.95, top=0.76, bottom=0.14)
    style_ax(ax)

    tickers = ["$CBLL\n(AI MedTech)", "$ABNB\n(Marketplace)", "$LLY\n(GLP-1 Leader)", "$MSCI\n(Index Moat)", "$ZETA\n(AI SaaS)", "$GRNT\n(US Energy)"]
    gm = [89.8, 86.6, 83.9, 82.9, 60.3, 41.0]
    yoy = [29.9, 18.9, 38.6, 12.4, 46.1, 57.3]

    x = np.arange(len(tickers))
    w = 0.36
    b1 = ax.bar(x - w/2, gm, w, label="Gross Margin (%)", color=GOLD, zorder=3)
    b2 = ax.bar(x + w/2, yoy, w, label="Q3 2026 YoY Revenue Growth (%)", color=CYAN, zorder=3)

    ax.set_xticks(x)
    ax.set_xticklabels(tickers, color=WHITE, fontweight="bold", fontsize=10)
    ax.set_ylabel("Percentage (%)", color=SLATE, fontsize=10.5)
    ax.set_ylim(0, 105)
    ax.legend(facecolor=NAVY, edgecolor=GRID, labelcolor=WHITE, fontsize=10, loc="upper right")
    for bar in b1:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, h + 1.8, f"{h:.1f}%", ha="center", va="bottom", color=GOLD, fontsize=9.5, fontweight="bold")
    for bar in b2:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, h + 1.8, f"+{h:.1f}%", ha="center", va="bottom", color=CYAN, fontsize=9.5, fontweight="bold")

    add_header_footer(
        fig,
        "Q3 2026 Watchlist Margin & Growth Matrix: Software Economics Beyond Tech",
        "Comparing Gross Margin Power vs. Top-Line Velocity Across 6 Covered US Equities (Nov 2026 Filings)",
        "Source: Q3 2026 corporate filings compiled by Global Quant & Value Desk. Educational research only — Not Financial Advice (NFA)."
    )
    out = os.path.join(OUT_DIR, "chart_watchlist_margin_growth.png")
    fig.savefig(out, dpi=160)
    plt.close(fig)
    print("WROTE:", out)


# 5. MSCI ($MSCI) 5-Quarter Unbroken Compounding + Forward P/E Scenarios
def make_msci():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 6.8), dpi=160)
    fig.subplots_adjust(left=0.06, right=0.96, top=0.76, bottom=0.14, wspace=0.26)

    quarters = ["25 Q3", "25 Q4", "26 Q1", "26 Q2", "26 Q3"]
    rev = [793.4, 822.5, 850.8, 867.0, 892.0]
    ni = [325.3, 284.7, 406.0, 342.0, 351.0]
    x = np.arange(len(quarters))
    w = 0.36
    style_ax(ax1)
    b1 = ax1.bar(x - w/2, rev, w, label="Revenue ($M)", color=CYAN, zorder=3)
    b2 = ax1.bar(x + w/2, ni, w, label="Net Income ($M)", color=GOLD, zorder=3)
    ax1.set_xticks(x)
    ax1.set_xticklabels(quarters, color=WHITE, fontweight="bold")
    ax1.set_ylabel("USD Millions ($M)", color=SLATE, fontsize=10)
    ax1.set_ylim(0, 1080)
    ax1.set_title("5-Quarter Unbroken Revenue Climb (+12.4% YoY)", color=WHITE, fontsize=11.5, fontweight="bold", pad=12)
    for bar in b1:
        h = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2, h + 18, f"${h:.0f}M", ha="center", va="bottom", color=CYAN, fontsize=8.5, fontweight="bold")
    for bar in b2:
        h = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2, h + 18, f"${h:.0f}M", ha="center", va="bottom", color=GOLD, fontsize=8.5, fontweight="bold")
    ax1.legend(facecolor=NAVY, edgecolor=GRID, labelcolor=WHITE, fontsize=9, loc="upper left")

    eps = 22.44  # $637.41 / 28.4x
    sc = ["Bear\n(24.0x P/E)", "Close\n(28.4x P/E)", "Base\n(29.0x P/E)", "Bull\n(34.0x P/E)"]
    px = [eps * 24.0, 637.41, eps * 29.0, eps * 34.0]
    c2 = [RED, SLATE, CYAN, GREEN]
    style_ax(ax2)
    b2 = ax2.bar(sc, px, width=0.52, color=c2, zorder=3)
    ax2.axhline(637.41, color=GOLD, linestyle="--", linewidth=1.2, alpha=0.85, zorder=2)
    ax2.set_ylim(0, 920)
    ax2.set_ylabel("Implied Share Price ($)", color=SLATE, fontsize=10)
    ax2.set_xticks(range(len(sc)))
    ax2.set_xticklabels(sc, color=WHITE, fontweight="bold", fontsize=9.5)
    ax2.set_title("Forward P/E Valuation Range (Fwd EPS ~$22.44)", color=WHITE, fontsize=11.5, fontweight="bold", pad=12)
    for bar, p in zip(b2, px):
        pct = ((p - 637.41) / 637.41) * 100
        tag = "Close" if abs(pct) < 0.1 else f"{pct:+.1f}%"
        ax2.text(bar.get_x() + bar.get_width()/2, p + 18, f"${p:.0f}\n({tag})", ha="center", va="bottom", color=WHITE, fontsize=9, fontweight="bold", bbox=dict(facecolor=PANEL, edgecolor="none", pad=1.8, alpha=0.92), zorder=5)

    add_header_footer(
        fig,
        "MSCI Inc. ($MSCI): 82.9% Gross Margin Index Monopoly & Fair Value Band",
        "Nov 27, 2026 Close: $637.41  |  Market Cap: $45.57B  |  Op Margin: 55.7%  |  TTM FCF: $1.19B  |  Inst. Own: 96.6%",
        "Source: Company filings & market snapshot (Nov 27, 2026). Educational research only — Not Financial Advice (NFA)."
    )
    out = os.path.join(OUT_DIR, "chart_msci_moat_valuation.png")
    fig.savefig(out, dpi=160)
    plt.close(fig)
    print("WROTE:", out)


# 6. Eli Lilly ($LLY) 5-Quarter GLP-1 Ramp + Forward P/E Scenarios
def make_lly():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 6.8), dpi=160)
    fig.subplots_adjust(left=0.06, right=0.96, top=0.76, bottom=0.14, wspace=0.26)

    quarters = ["25 Q3", "25 Q4", "26 Q1", "26 Q2", "26 Q3"]
    rev = [17.60, 19.29, 19.80, 22.97, 24.40]
    ni = [5.58, 6.64, 7.40, 7.09, 6.45]
    x = np.arange(len(quarters))
    w = 0.36
    style_ax(ax1)
    b1 = ax1.bar(x - w/2, rev, w, label="Revenue ($B)", color=CYAN, zorder=3)
    b2 = ax1.bar(x + w/2, ni, w, label="Net Income ($B)", color=GOLD, zorder=3)
    ax1.set_xticks(x)
    ax1.set_xticklabels(quarters, color=WHITE, fontweight="bold")
    ax1.set_ylabel("USD Billions ($B)", color=SLATE, fontsize=10)
    ax1.set_ylim(0, 29.5)
    ax1.set_title("5-Quarter GLP-1 Revenue Surge (+38.6% YoY)", color=WHITE, fontsize=11.5, fontweight="bold", pad=12)
    for bar in b1:
        h = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2, h + 0.5, f"${h:.1f}B", ha="center", va="bottom", color=CYAN, fontsize=8.5, fontweight="bold")
    for bar in b2:
        h = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2, h + 0.5, f"${h:.1f}B", ha="center", va="bottom", color=GOLD, fontsize=8.5, fontweight="bold")
    ax1.legend(facecolor=NAVY, edgecolor=GRID, labelcolor=WHITE, fontsize=9, loc="upper left")

    eps = 51.00
    sc = ["Bear\n(24.0x P/E)", "Close\n(27.3x Fwd)", "Base\n(30.0x P/E)", "Bull\n(36.0x P/E)"]
    px = [eps * 24.0, 1392.38, eps * 30.0, eps * 36.0]
    c2 = [RED, SLATE, CYAN, GREEN]
    style_ax(ax2)
    b2 = ax2.bar(sc, px, width=0.52, color=c2, zorder=3)
    ax2.axhline(1392.38, color=GOLD, linestyle="--", linewidth=1.2, alpha=0.85, zorder=2)
    ax2.set_ylim(0, 2200)
    ax2.set_ylabel("Implied Share Price ($)", color=SLATE, fontsize=10)
    ax2.set_xticks(range(len(sc)))
    ax2.set_xticklabels(sc, color=WHITE, fontweight="bold", fontsize=9.5)
    ax2.set_title("Forward P/E Compression (Trailing 45.2x -> Fwd 27.3x)", color=WHITE, fontsize=11.5, fontweight="bold", pad=12)
    for bar, p in zip(b2, px):
        pct = ((p - 1392.38) / 1392.38) * 100
        tag = "Close" if abs(pct) < 0.1 else f"{pct:+.1f}%"
        ax2.text(bar.get_x() + bar.get_width()/2, p + 40, f"${p:,.0f}\n({tag})", ha="center", va="bottom", color=WHITE, fontsize=9, fontweight="bold", bbox=dict(facecolor=PANEL, edgecolor="none", pad=1.8, alpha=0.92), zorder=5)

    add_header_footer(
        fig,
        "Eli Lilly ($LLY): $1.24T Giant Growing +38.6% With 83.9% Gross Margins",
        "Nov 27, 2026 Close: $1,392.38  |  Q3 OpInc: $13.09B (53.7% Margin)  |  ROE: 86.0%  |  Fwd EPS: ~$51.00",
        "Source: Company filings & market snapshot (Nov 27, 2026). Educational research only — Not Financial Advice (NFA)."
    )
    out = os.path.join(OUT_DIR, "chart_lly_glp1_valuation.png")
    fig.savefig(out, dpi=160)
    plt.close(fig)
    print("WROTE:", out)


# 7. M5 MacBook Air ($999) vs 32GB Ryzen Mini PC ($749) Value Breakdown
def make_m5_minipc():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 6.8), dpi=160)
    fig.subplots_adjust(left=0.07, right=0.96, top=0.76, bottom=0.14, wspace=0.26)

    # Panel 1: Price & Dollar Cost per GB RAM
    cats = ["Street Price ($)", "Price per GB RAM ($)"]
    m5_v = [999, 62.4]
    mp_v = [749, 23.4]
    x = np.arange(len(cats))
    w = 0.34
    style_ax(ax1)
    b1 = ax1.bar(x - w/2, m5_v, w, label="M5 MacBook Air (16GB / 512GB)", color=CYAN, zorder=3)
    b2 = ax1.bar(x + w/2, mp_v, w, label="Ryzen 7 Mini PC (32GB / 1TB)", color=GOLD, zorder=3)
    ax1.set_xticks(x)
    ax1.set_xticklabels(cats, color=WHITE, fontweight="bold", fontsize=10)
    ax1.set_ylabel("USD ($)", color=SLATE, fontsize=10)
    ax1.set_ylim(0, 1220)
    ax1.set_title("Total Cost & Memory Value Efficiency", color=WHITE, fontsize=11.5, fontweight="bold", pad=12)
    for bar, v in zip(b1, m5_v):
        lbl = f"${v:,.0f}" if v > 100 else f"${v:.1f}/GB"
        ax1.text(bar.get_x() + bar.get_width()/2, v + 22, lbl, ha="center", va="bottom", color=CYAN, fontsize=9.5, fontweight="bold")
    for bar, v in zip(b2, mp_v):
        lbl = f"${v:,.0f}\n(-$250)" if v > 100 else f"${v:.1f}/GB\n(2.7x cheaper)"
        ax1.text(bar.get_x() + bar.get_width()/2, v + 22, lbl, ha="center", va="bottom", color=GOLD, fontsize=9, fontweight="bold")
    ax1.legend(facecolor=NAVY, edgecolor=GRID, labelcolor=WHITE, fontsize=9, loc="upper right")

    # Panel 2: Hardware Capacity Multiplier (RAM GB & SSD Normalized)
    specs = ["RAM Capacity\n(GB)", "SSD Storage\n(x100 GB)", "Portability\n(Battery Score)"]
    m5_s = [16, 5.12, 10]
    mp_s = [32, 10.24, 1]
    x2 = np.arange(len(specs))
    style_ax(ax2)
    b3 = ax2.bar(x2 - w/2, m5_s, w, label="M5 MacBook Air (2.71 lbs)", color=CYAN, zorder=3)
    b4 = ax2.bar(x2 + w/2, mp_s, w, label="32GB Ryzen Mini PC (Desk)", color=GOLD, zorder=3)
    ax2.set_xticks(x2)
    ax2.set_xticklabels(specs, color=WHITE, fontweight="bold", fontsize=9.5)
    ax2.set_ylim(0, 40)
    ax2.set_title("Desk Hardware Specs vs. Mobile Portability", color=WHITE, fontsize=11.5, fontweight="bold", pad=12)
    m5_lbl = ["16 GB", "512 GB", "18h Battery"]
    mp_lbl = ["32 GB (2x)", "1 TB (2x)", "AC Only"]
    for bar, lbl in zip(b3, m5_lbl):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.9, lbl, ha="center", va="bottom", color=CYAN, fontsize=9, fontweight="bold")
    for bar, lbl in zip(b4, mp_lbl):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.9, lbl, ha="center", va="bottom", color=GOLD, fontsize=9, fontweight="bold")
    ax2.legend(facecolor=NAVY, edgecolor=GRID, labelcolor=WHITE, fontsize=9, loc="upper right")

    add_header_footer(
        fig,
        "Apple M5 MacBook Air ($999) vs. 32GB Ryzen Mini PC ($749): The Desk Math",
        "Same ~$1K Dev Budget: Double Your RAM & SSD for $250 Less — Or Pay $250 for 2.71 lbs All-Day Battery Mobility",
        "Comparison based on Nov 2026 US street pricing (16GB/512GB M5 Air vs. 32GB DDR5 / 1TB NVMe Ryzen 7 Mini PC)."
    )
    out = os.path.join(OUT_DIR, "chart_m5_vs_minipc.png")
    fig.savefig(out, dpi=160)
    plt.close(fig)
    print("WROTE:", out)


# 8. 27-Inch 4K (163 PPI) vs QHD 144Hz (109 PPI) Clarity Chart
def make_4k_qhd():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 6.8), dpi=160)
    fig.subplots_adjust(left=0.07, right=0.96, top=0.76, bottom=0.14, wspace=0.26)

    # Panel 1: PPI Comparison
    panels = ["27\" 1080p\nFHD", "27\" 1440p\nQHD (144Hz)", "27\" 4K UHD\n(HiDPI Sweet Spot)", "Apple 27\" 5K\nStudio Display"]
    ppis = [82, 109, 163, 218]
    cols = [RED, "#f59e0b", GREEN, CYAN]
    style_ax(ax1)
    bars = ax1.bar(panels, ppis, width=0.52, color=cols, zorder=3)
    ax1.axhline(150, color=GOLD, linestyle="--", linewidth=1.2, alpha=0.9, zorder=2)
    ax1.text(0.05, 155, "macOS Sharp Text Threshold (~150+ PPI)", color=GOLD, fontsize=8.5, fontweight="bold")
    ax1.set_ylim(0, 260)
    ax1.set_ylabel("Pixels Per Inch (PPI)", color=SLATE, fontsize=10)
    ax1.set_xticks(range(len(panels)))
    ax1.set_xticklabels(panels, color=WHITE, fontweight="bold", fontsize=9)
    ax1.set_title("Text Sharpness at 27 Inches (macOS HiDPI)", color=WHITE, fontsize=11.5, fontweight="bold", pad=12)
    for bar, p in zip(bars, ppis):
        ax1.text(bar.get_x() + bar.get_width()/2, p + 6, f"{p} PPI", ha="center", va="bottom", color=WHITE, fontsize=9.5, fontweight="bold")

    # Panel 2: Typical US Street Price vs Pixel Count (Millions)
    m_names = ["27\" QHD 144Hz\n(Windows Gaming)", "LG 27UP850K\n(4K 60Hz / 96W)", "Dell S2725QC\n(4K 120Hz / 65W)", "Apple Studio\n(5K 60Hz)"]
    prices = [249, 379, 399, 1599]
    c2 = ["#f59e0b", CYAN, GREEN, SLATE]
    style_ax(ax2)
    b2 = ax2.bar(m_names, prices, width=0.52, color=c2, zorder=3)
    ax2.set_ylim(0, 1880)
    ax2.set_ylabel("Typical US Street Price ($)", color=SLATE, fontsize=10)
    ax2.set_xticks(range(len(m_names)))
    ax2.set_xticklabels(m_names, color=WHITE, fontweight="bold", fontsize=8.8)
    ax2.set_title("Why Sub-$400 4K Monitors Crush $1,599 5K Value", color=WHITE, fontsize=11.5, fontweight="bold", pad=12)
    tags = ["3.7M px", "8.3M px\n(96W PD)", "8.3M px\n(120Hz!)", "14.7M px\n(4x cost)"]
    for bar, p, t in zip(b2, prices, tags):
        ax2.text(bar.get_x() + bar.get_width()/2, p + 35, f"${p:,}\n{t}", ha="center", va="bottom", color=WHITE, fontsize=8.8, fontweight="bold")

    add_header_footer(
        fig,
        "27-Inch 4K (163 PPI) vs. QHD 144Hz (109 PPI): Why MacBook Coders Regret 1440p",
        "macOS Dropped Subpixel Antialiasing — 4K Delivers 2.25x More Pixels Than QHD for Only ~$130-$150 Extra",
        "US Street Price Benchmarks (Dec 2026). Full interactive monitor value calculator at quant-value-desk.github.io/global_engine_en."
    )
    out = os.path.join(OUT_DIR, "chart_4k_vs_qhd_ppi.png")
    fig.savefig(out, dpi=160)
    plt.close(fig)
    print("WROTE:", out)


if __name__ == "__main__":
    make_abnb()
    make_cbll()
    make_ecoflow()
    make_compounders()
    make_msci()
    make_lly()
    make_m5_minipc()
    make_4k_qhd()
