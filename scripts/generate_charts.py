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


if __name__ == "__main__":
    make_abnb()
    make_cbll()
    make_ecoflow()
    make_compounders()
