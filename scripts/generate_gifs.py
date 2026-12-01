import os
import io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

OUT_DIR = r"C:\Projects\global_engine_en\docs\assets\gifs"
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
plt.rcParams["text.parse_math"] = False


def fig_to_pil(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=110)
    plt.close(fig)
    buf.seek(0)
    return Image.open(buf).convert("P", palette=Image.ADAPTIVE, colors=128)


# GIF 1: 65W GaN Throttling vs 100W GaN Full Power (Multi-Port USB-C Demo)
def make_usbc_gif():
    frames = []
    durations = []

    # 3 smooth stages:
    # Stage 1: MacBook alone on 65W (65W OK)
    # Stage 2: Phone plugged into 65W brick -> MacBook drops to 45W (WARNING!)
    # Stage 3: Switched to 100W GaN -> MacBook 65W + Phone 30W (FULL SPEED OK!)
    steps = [
        ("STEP 1: MacBook Alone on 65W Brick", 65, 0, CYAN, SLATE, "65W -> Laptop Charges Normally", GREEN, 1100),
        ("STEP 2: Plug in iPhone (20W) on 65W Brick...", 55, 10, "#f59e0b", GOLD, "Port Re-Negotiating...", "#f59e0b", 350),
        ("STEP 2: 65W Multi-Port Split Triggers!", 45, 20, RED, GOLD, "THROTTLED! Laptop Drops to 45W (Slow/Drain)", RED, 1500),
        ("STEP 3: Switch to 100W GaN Charger...", 55, 25, CYAN, GOLD, "Upgrading Power Headroom...", CYAN, 350),
        ("STEP 3: 100W GaN Dual-Port (65W + 30W)", 65, 30, GREEN, GOLD, "FULL SPEED! Laptop 65W + Phone 30W Fast Charge", GREEN, 1700),
    ]

    for subtitle, lap_w, ph_w, lap_col, ph_col, banner_txt, banner_col, dur in steps:
        fig, ax = plt.subplots(figsize=(9.2, 5.0), dpi=110)
        fig.patch.set_facecolor(NAVY)
        fig.subplots_adjust(left=0.14, right=0.94, top=0.72, bottom=0.22)
        ax.set_facecolor(PANEL)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(GRID)
        ax.spines["bottom"].set_color(GRID)
        ax.tick_params(colors=WHITE, labelsize=10)
        ax.xaxis.grid(True, color=GRID, linestyle="--", alpha=0.5)
        ax.set_axisbelow(True)

        labels = ["Phone / Tablet\n(USB-C Port 2)", "MacBook Air/Pro\n(USB-C Port 1)"]
        vals = [ph_w, lap_w]
        cols = [ph_col, lap_col]
        bars = ax.barh(labels, vals, height=0.46, color=cols, zorder=3)
        ax.axvline(65, color=GOLD, linestyle="--", linewidth=1.3, alpha=0.85, zorder=2)
        ax.text(66, 0.05, "65W Full-Speed\nLaptop Target", color=GOLD, fontsize=8.5, fontweight="bold")
        ax.set_xlim(0, 88)
        ax.set_xlabel("Live Output Wattage (W)", color=SLATE, fontsize=9.5)
        for bar, v in zip(bars, vals):
            ax.text(v + 1.5, bar.get_y() + bar.get_height()/2, f"{v}W", va="center", color=WHITE, fontsize=11, fontweight="bold")

        fig.text(0.05, 0.92, "LIVE SIMULATION  |  WHY 65W MULTI-PORT CHARGERS THROTTLE YOUR MACBOOK", color=GOLD, fontsize=9, fontweight="bold")
        fig.text(0.05, 0.835, subtitle, color=WHITE, fontsize=14.5, fontweight="bold")
        fig.text(0.50, 0.055, banner_txt, color=banner_col, fontsize=11.5, fontweight="bold", ha="center",
                 bbox=dict(facecolor="#0b1220", edgecolor=banner_col, boxstyle="round,pad=0.45", linewidth=1.4))

        frames.append(fig_to_pil(fig))
        durations.append(dur)

    out = os.path.join(OUT_DIR, "gif_usbc_power_demo.gif")
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=durations, loop=0, optimize=True)
    print("WROTE GIF:", out, os.path.getsize(out))


# GIF 2: Forward P/E Multiple Sensitivity Live Sweep ($ABNB & $LLY Style Demo)
def make_pe_gif():
    frames = []
    durations = []

    # Animate Airbnb ($ABNB) Fwd EPS $6.35 across 22x -> 34x vs Close $179.16
    eps = 6.35
    close_px = 179.16
    multiples = [22, 24, 26, 28, 30, 32, 34, 30, 26]
    for m in multiples:
        fair = eps * m
        diff_pct = ((fair - close_px) / close_px) * 100
        zone = "BEAR ZONE (Multiple Compression)" if m <= 24 else ("FAIR VALUE ZONE (Near Current 28.2x)" if m <= 28 else "BULL ZONE (Software Re-Rating)")
        z_col = RED if m <= 24 else (CYAN if m <= 28 else GREEN)

        fig, ax = plt.subplots(figsize=(9.2, 5.0), dpi=110)
        fig.patch.set_facecolor(NAVY)
        fig.subplots_adjust(left=0.11, right=0.94, top=0.72, bottom=0.22)
        ax.set_facecolor(PANEL)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(GRID)
        ax.spines["bottom"].set_color(GRID)
        ax.tick_params(colors=WHITE, labelsize=9.5)
        ax.yaxis.grid(True, color=GRID, linestyle="--", alpha=0.5)
        ax.set_axisbelow(True)

        xs = np.array([22, 24, 26, 28, 30, 32, 34])
        ys = xs * eps
        bar_cols = [z_col if x == m else "#334155" for x in xs]
        bars = ax.bar([f"{x}x" for x in xs], ys, width=0.55, color=bar_cols, zorder=3)
        ax.axhline(close_px, color=GOLD, linestyle="--", linewidth=1.4, zorder=4)
        ax.text(0.05, close_px + 5, f"Current Close: ${close_px:.2f} (28.2x)", color=GOLD, fontsize=8.8, fontweight="bold")
        ax.set_ylim(0, 255)
        ax.set_ylabel("Implied Share Price ($)", color=SLATE, fontsize=9.5)

        idx = list(xs).index(m)
        ax.text(idx, fair + 7, f"${fair:.2f}\n({diff_pct:+.1f}%)", ha="center", va="bottom", color=WHITE, fontsize=10, fontweight="bold",
                bbox=dict(facecolor=PANEL, edgecolor=z_col, pad=2.2, linewidth=1.2), zorder=5)

        fig.text(0.05, 0.92, "INTERACTIVE P/E SIMULATOR PREVIEW  |  AIRBNB ($ABNB) FWD EPS ~$6.35", color=GOLD, fontsize=9, fontweight="bold")
        fig.text(0.05, 0.835, f"Testing Forward Multiple: {m}x  ->  Implied Fair Value ${fair:.2f} ({diff_pct:+.1f}%)", color=WHITE, fontsize=14, fontweight="bold")
        fig.text(0.50, 0.055, zone, color=z_col, fontsize=11, fontweight="bold", ha="center",
                 bbox=dict(facecolor="#0b1220", edgecolor=z_col, boxstyle="round,pad=0.4", linewidth=1.3))

        frames.append(fig_to_pil(fig))
        durations.append(900 if m in (22, 28, 34) else 520)

    out = os.path.join(OUT_DIR, "gif_pe_valuation_demo.gif")
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=durations, loop=0, optimize=True)
    print("WROTE GIF:", out, os.path.getsize(out))


def make_stock_pe_gif(filename, ticker_label, eps, close_px, cur_pe, multiples, bear_cut, fair_cut):
    frames = []
    durations = []
    xs = sorted(set(multiples))
    ys = [x * eps for x in xs]
    ymax = max(ys) * 1.18
    for m in multiples:
        fair = eps * m
        diff_pct = ((fair - close_px) / close_px) * 100
        zone = f"BEAR ZONE (<={bear_cut}x Compression)" if m <= bear_cut else (f"FAIR VALUE ZONE (Near {cur_pe}x)" if m <= fair_cut else "BULL ZONE (Premium Multiple)")
        z_col = RED if m <= bear_cut else (CYAN if m <= fair_cut else GREEN)

        fig, ax = plt.subplots(figsize=(9.2, 5.0), dpi=110)
        fig.patch.set_facecolor(NAVY)
        fig.subplots_adjust(left=0.12, right=0.94, top=0.72, bottom=0.22)
        ax.set_facecolor(PANEL)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(GRID)
        ax.spines["bottom"].set_color(GRID)
        ax.tick_params(colors=WHITE, labelsize=9.5)
        ax.yaxis.grid(True, color=GRID, linestyle="--", alpha=0.5)
        ax.set_axisbelow(True)

        bar_cols = [z_col if x == m else "#334155" for x in xs]
        ax.bar([f"{x}x" for x in xs], ys, width=0.55, color=bar_cols, zorder=3)
        ax.axhline(close_px, color=GOLD, linestyle="--", linewidth=1.4, zorder=4)
        ax.text(0.05, close_px + ymax * 0.02, f"Current Close: ${close_px:,.2f} ({cur_pe}x)", color=GOLD, fontsize=8.8, fontweight="bold")
        ax.set_ylim(0, ymax)
        ax.set_ylabel("Implied Share Price ($)", color=SLATE, fontsize=9.5)

        idx = xs.index(m)
        ax.text(idx, fair + ymax * 0.03, f"${fair:,.0f}\n({diff_pct:+.1f}%)", ha="center", va="bottom", color=WHITE, fontsize=9.8, fontweight="bold",
                bbox=dict(facecolor=PANEL, edgecolor=z_col, pad=2.2, linewidth=1.2), zorder=5)

        fig.text(0.05, 0.92, f"INTERACTIVE P/E SIMULATOR PREVIEW  |  {ticker_label} FWD EPS ~${eps:.2f}", color=GOLD, fontsize=9, fontweight="bold")
        fig.text(0.05, 0.835, f"Forward P/E: {m}x  ->  Implied Target ${fair:,.0f} ({diff_pct:+.1f}%)", color=WHITE, fontsize=14, fontweight="bold")
        fig.text(0.50, 0.055, zone, color=z_col, fontsize=11, fontweight="bold", ha="center",
                 bbox=dict(facecolor="#0b1220", edgecolor=z_col, boxstyle="round,pad=0.4", linewidth=1.3))

        frames.append(fig_to_pil(fig))
        durations.append(900 if m in (xs[0], xs[len(xs)//2], xs[-1]) else 520)

    out = os.path.join(OUT_DIR, filename)
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=durations, loop=0, optimize=True)
    print("WROTE GIF:", out, os.path.getsize(out))


def make_4k_ppi_gif():
    frames = []
    durations = []
    stages = [
        ("METRIC 1: Total Pixel Count on a 27-Inch Panel", "27\" QHD (2560x1440)", 3.69, "#f59e0b", "27\" 4K UHD (3840x2160)", 8.29, GREEN, 10.5, "Millions of Pixels", "3.69M px", "8.29M px (2.25x)", "4K Packs 2.25x More Pixels Into the Exact Same 27-Inch Frame", GREEN, 1600),
        ("METRIC 2: Text Density (macOS Needs ~150+ PPI for Crisp Fonts)", "27\" QHD (109 PPI)", 109, RED, "27\" 4K UHD (163 PPI)", 163, CYAN, 200, "Pixels Per Inch (PPI)", "109 PPI (Soft on macOS)", "163 PPI (Crisp HiDPI)", "macOS Dropped Subpixel Smoothing -> 163 PPI Restores Sharp Code", CYAN, 1600),
        ("METRIC 3: Typical US Street Price vs. One-Cable USB-C PD", "27\" QHD 144Hz Gaming", 249, "#f59e0b", "27\" 4K USB-C (65W-96W)", 379, GOLD, 480, "Typical US Street Price ($)", "$249 (No PD)", "$379 (+$130 One-Cable)", "Only ~$130 Extra Replaces Your Charger Brick & Fixes Blurry Text", GOLD, 1700),
    ]
    for title, l1, v1, c1, l2, v2, c2, xmax, xlabel, t1, t2, banner, bcol, dur in stages:
        fig, ax = plt.subplots(figsize=(9.2, 5.0), dpi=110)
        fig.patch.set_facecolor(NAVY)
        fig.subplots_adjust(left=0.25, right=0.92, top=0.72, bottom=0.23)
        ax.set_facecolor(PANEL)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(GRID)
        ax.spines["bottom"].set_color(GRID)
        ax.tick_params(colors=WHITE, labelsize=9.8)
        ax.xaxis.grid(True, color=GRID, linestyle="--", alpha=0.5)
        ax.set_axisbelow(True)

        bars = ax.barh([l1, l2], [v1, v2], height=0.45, color=[c1, c2], zorder=3)
        ax.set_xlim(0, xmax)
        ax.set_xlabel(xlabel, color=SLATE, fontsize=9.5)
        ax.text(v1 + xmax * 0.02, bars[0].get_y() + bars[0].get_height()/2, t1, va="center", color=WHITE, fontsize=10, fontweight="bold")
        ax.text(v2 + xmax * 0.02, bars[1].get_y() + bars[1].get_height()/2, t2, va="center", color=WHITE, fontsize=10, fontweight="bold")

        fig.text(0.05, 0.92, "27-INCH MONITOR SHOWDOWN  |  QHD 144Hz (109 PPI) vs. 4K UHD (163 PPI)", color=GOLD, fontsize=9, fontweight="bold")
        fig.text(0.05, 0.835, title, color=WHITE, fontsize=13.5, fontweight="bold")
        fig.text(0.50, 0.055, banner, color=bcol, fontsize=10.8, fontweight="bold", ha="center",
                 bbox=dict(facecolor="#0b1220", edgecolor=bcol, boxstyle="round,pad=0.4", linewidth=1.3))

        frames.append(fig_to_pil(fig))
        durations.append(dur)

    out = os.path.join(OUT_DIR, "gif_4k_vs_qhd_demo.gif")
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=durations, loop=0, optimize=True)
    print("WROTE GIF:", out, os.path.getsize(out))


def make_m5_minipc_gif():
    frames = []
    durations = []
    stages = [
        ("SCENARIO 1: Base Street Price Comparison (Nov 2026 US)", ["Ryzen 7 Mini PC\n(32GB / 1TB)", "M5 MacBook Air\n(16GB / 512GB)", "32GB Laptop Tier\n(Upgraded Air)"], [749, 999, 1599], [GOLD, CYAN, RED], 1900, "USD Street Price ($)", ["$749", "$999 (+$250)", "~$1,599 (+$850)"], "Apple's Soldered RAM/SSD Tiers Double Your Cost for 32GB/1TB", GOLD, 1700),
        ("SCENARIO 2: Real Dollar Cost per GB of RAM", ["Ryzen 7 Mini PC\n(32GB DDR5)", "M5 MacBook Air\n(16GB Unified)", "32GB Laptop Tier\n(Upgraded Air)"], [23.4, 62.4, 50.0], [GREEN, CYAN, "#f59e0b"], 80, "USD per GB of RAM ($/GB)", ["$23.4/GB (Best)", "$62.4/GB", "$50.0/GB"], "Desk-Bound Docker & Local LLM Builders Get 2.7x Better RAM Value on Mini PC", GREEN, 1700),
        ("SCENARIO 3: Unplugged Portability & Battery Life", ["Ryzen 7 Mini PC\n(Wall Power Only)", "M5 MacBook Air\n(2.71 lbs Silent)", "32GB Laptop Tier\n(2.71 lbs Silent)"], [0.5, 18, 18], [RED, CYAN, CYAN], 24, "Unplugged Hours (Battery)", ["0 hrs (Desk Only)", "Up to 18 hrs", "Up to 18 hrs"], "Commuters & Cafe Workers Should Pick the 2.71 lb M5 Air Without Hesitation", CYAN, 1700),
    ]
    for title, labels, vals, cols, xmax, xlabel, tags, banner, bcol, dur in stages:
        fig, ax = plt.subplots(figsize=(9.2, 5.0), dpi=110)
        fig.patch.set_facecolor(NAVY)
        fig.subplots_adjust(left=0.23, right=0.90, top=0.72, bottom=0.23)
        ax.set_facecolor(PANEL)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(GRID)
        ax.spines["bottom"].set_color(GRID)
        ax.tick_params(colors=WHITE, labelsize=9.5)
        ax.xaxis.grid(True, color=GRID, linestyle="--", alpha=0.5)
        ax.set_axisbelow(True)

        bars = ax.barh(labels, vals, height=0.46, color=cols, zorder=3)
        ax.set_xlim(0, xmax)
        ax.set_xlabel(xlabel, color=SLATE, fontsize=9.5)
        for bar, v, t in zip(bars, vals, tags):
            ax.text(v + xmax * 0.02, bar.get_y() + bar.get_height()/2, t, va="center", color=WHITE, fontsize=9.8, fontweight="bold")

        fig.text(0.05, 0.92, "DEV BUDGET SHOWDOWN  |  M5 MACBOOK AIR ($999) vs. 32GB RYZEN MINI PC ($749)", color=GOLD, fontsize=9, fontweight="bold")
        fig.text(0.05, 0.835, title, color=WHITE, fontsize=13.5, fontweight="bold")
        fig.text(0.50, 0.055, banner, color=bcol, fontsize=10.5, fontweight="bold", ha="center",
                 bbox=dict(facecolor="#0b1220", edgecolor=bcol, boxstyle="round,pad=0.4", linewidth=1.3))

        frames.append(fig_to_pil(fig))
        durations.append(dur)

    out = os.path.join(OUT_DIR, "gif_m5_vs_minipc_demo.gif")
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=durations, loop=0, optimize=True)
    print("WROTE GIF:", out, os.path.getsize(out))


def make_cbll_ps_gif():
    frames = []
    durations = []
    rps = 145.0 / 38.9  # $3.7275 NTM rev/share
    close_px = 29.29
    multiples = [6.5, 7.5, 8.5, 9.5, 10.5, 11.5, 12.5, 10.5, 8.5]
    xs = sorted(set(multiples))
    ys = [x * rps for x in xs]
    ymax = max(ys) * 1.22
    for m in multiples:
        fair = rps * m
        diff_pct = ((fair - close_px) / close_px) * 100
        zone = "BEAR ZONE (Multiple Compression)" if m <= 7.5 else ("BASE ZONE (Near Current Valuation)" if m <= 9.5 else "BULL ZONE (MedTech Premium)")
        z_col = RED if m <= 7.5 else (CYAN if m <= 9.5 else GREEN)

        fig, ax = plt.subplots(figsize=(9.2, 5.0), dpi=110)
        fig.patch.set_facecolor(NAVY)
        fig.subplots_adjust(left=0.11, right=0.94, top=0.72, bottom=0.22)
        ax.set_facecolor(PANEL)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(GRID)
        ax.spines["bottom"].set_color(GRID)
        ax.tick_params(colors=WHITE, labelsize=9.5)
        ax.yaxis.grid(True, color=GRID, linestyle="--", alpha=0.5)
        ax.set_axisbelow(True)

        bar_cols = [z_col if x == m else "#334155" for x in xs]
        ax.bar([f"{x:.1f}x" for x in xs], ys, width=0.55, color=bar_cols, zorder=3)
        ax.axhline(close_px, color=GOLD, linestyle="--", linewidth=1.4, zorder=4)
        ax.text(0.05, close_px + ymax * 0.025, f"Breakout Close: ${close_px:.2f} (10.5x TTM P/S)", color=GOLD, fontsize=8.8, fontweight="bold")
        ax.set_ylim(0, ymax)
        ax.set_ylabel("Implied Share Price ($)", color=SLATE, fontsize=9.5)

        idx = xs.index(m)
        ax.text(idx, fair + ymax * 0.03, f"${fair:.2f}\n({diff_pct:+.1f}%)", ha="center", va="bottom", color=WHITE, fontsize=9.5, fontweight="bold",
                bbox=dict(facecolor=PANEL, edgecolor=z_col, pad=2.0, linewidth=1.2), zorder=5)

        fig.text(0.05, 0.92, "FORWARD P/S SENSITIVITY  |  CERIBELL ($CBLL) NTM REV $145M (89.8% GM)", color=GOLD, fontsize=9, fontweight="bold")
        fig.text(0.05, 0.835, f"Testing Forward P/S: {m:.1f}x  ->  Implied Target ${fair:.2f} ({diff_pct:+.1f}%)", color=WHITE, fontsize=14, fontweight="bold")
        fig.text(0.50, 0.055, zone, color=z_col, fontsize=11, fontweight="bold", ha="center",
                 bbox=dict(facecolor="#0b1220", edgecolor=z_col, boxstyle="round,pad=0.4", linewidth=1.3))

        frames.append(fig_to_pil(fig))
        durations.append(900 if m in (6.5, 9.5, 12.5) else 500)

    out = os.path.join(OUT_DIR, "gif_cbll_ps_demo.gif")
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=durations, loop=0, optimize=True)
    print("WROTE GIF:", out, os.path.getsize(out))


def make_ecoflow_gif():
    frames = []
    durations = []
    stages = [
        ("STEP 1: Naive Box Math (1,024Wh / 120W Home Office)", ["Rated Spec\n(1,024Wh)", "Real 120V AC\n(~840Wh)", "AC + 20W Idle\n(140W Draw)"], [8.5, 0, 0], [SLATE, CYAN, RED], "Box Spec Claims 8.5 Hours — Before Real Inverter Physics Hits", SLATE, 1300),
        ("STEP 2: 120V DC->AC Inverter Tax (~18% Conversion Loss)", ["Rated Spec\n(1,024Wh)", "Real 120V AC\n(~840Wh)", "AC + 20W Idle\n(140W Draw)"], [8.5, 7.0, 0], [SLATE, GOLD, RED], "Inverter Heat Cuts Usable Energy to ~840Wh -> 7.0 Hours", GOLD, 1400),
        ("STEP 3: Add Hidden 20W AC Standby Overhead!", ["Rated Spec\n(1,024Wh)", "Real 120V AC\n(~840Wh)", "AC + 20W Idle\n(140W Draw)"], [8.5, 7.0, 6.0], [SLATE, GOLD, RED], "Leaving AC On Burns ~20W/hr Idle -> Drops Real Runtime to 6.0 hrs!", RED, 1700),
        ("PRO FIX: Turn 120V AC OFF -> Use 100W USB-C PD + 12V DC", ["120V AC On\n(120W + 20W)", "USB-C + 12V DC\n(No Inverter)", "Wi-Fi Router\n(25W DC Only)"], [6.0, 11.5, 36.8], [RED, GREEN, CYAN], "Skipping AC Inverter Boosts Efficiency to ~90%+ (Router Runs 36+ hrs!)", GREEN, 1800),
    ]
    for title, labels, vals, cols, banner, bcol, dur in stages:
        fig, ax = plt.subplots(figsize=(9.2, 5.0), dpi=110)
        fig.patch.set_facecolor(NAVY)
        fig.subplots_adjust(left=0.21, right=0.92, top=0.72, bottom=0.23)
        ax.set_facecolor(PANEL)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(GRID)
        ax.spines["bottom"].set_color(GRID)
        ax.tick_params(colors=WHITE, labelsize=9.5)
        ax.xaxis.grid(True, color=GRID, linestyle="--", alpha=0.5)
        ax.set_axisbelow(True)

        xmax = 44 if max(vals) > 15 else 11
        bars = ax.barh(labels, vals, height=0.46, color=cols, zorder=3)
        ax.set_xlim(0, xmax)
        ax.set_xlabel("Continuous Runtime (Hours)", color=SLATE, fontsize=9.5)
        for bar, v in zip(bars, vals):
            if v > 0:
                ax.text(v + xmax * 0.02, bar.get_y() + bar.get_height()/2, f"{v:.1f} hrs", va="center", color=WHITE, fontsize=10, fontweight="bold")

        fig.text(0.05, 0.92, "ECOFLOW DELTA 2 (1,024Wh)  |  120V AC INVERTER LOSS vs. DC / USB-C DIRECT", color=GOLD, fontsize=9, fontweight="bold")
        fig.text(0.05, 0.835, title, color=WHITE, fontsize=13.5, fontweight="bold")
        fig.text(0.50, 0.055, banner, color=bcol, fontsize=10.5, fontweight="bold", ha="center",
                 bbox=dict(facecolor="#0b1220", edgecolor=bcol, boxstyle="round,pad=0.4", linewidth=1.3))

        frames.append(fig_to_pil(fig))
        durations.append(dur)

    out = os.path.join(OUT_DIR, "gif_ecoflow_runtime_demo.gif")
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=durations, loop=0, optimize=True)
    print("WROTE GIF:", out, os.path.getsize(out))


if __name__ == "__main__":
    make_usbc_gif()
    make_pe_gif()
    make_stock_pe_gif("gif_lly_pe_demo.gif", "ELI LILLY ($LLY)", 51.00, 1392.38, "27.3", [24, 26, 28, 30, 32, 34, 36, 30, 26], 25, 30)
    make_stock_pe_gif("gif_msci_pe_demo.gif", "MSCI INC. ($MSCI)", 22.44, 637.41, "28.4", [24, 26, 28, 30, 32, 34, 30, 26], 25, 30)
    make_4k_ppi_gif()
    make_m5_minipc_gif()
    make_cbll_ps_gif()
    make_ecoflow_gif()
