"""Build 1000x1500 (2:3 vertical) high-CTR Pinterest Pin PNGs + verified pin_queue.json (Days 1-4)."""
import json
from pathlib import Path
import textwrap
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"C:\Projects\global_engine_en")
ASSETS = ROOT / "docs" / "assets"
OUT = ASSETS / "pins"
OUT.mkdir(parents=True, exist_ok=True)

BASE_URL = "https://quant-value-desk.github.io/global_engine_en"
W, H = 1000, 1500
NAVY = (15, 23, 42)
SLATE = (30, 41, 59)
GOLD = (212, 175, 86)
WHITE = (248, 250, 252)
MUTED = (148, 163, 184)
BORDER = (51, 65, 85)


def load_font(size: int, bold: bool = True) -> ImageFont.FreeTypeFont:
    candidates = (
        [
            r"C:\Windows\Fonts\segoeuib.ttf",
            r"C:\Windows\Fonts\arialbd.ttf",
            r"C:\Windows\Fonts\calibrib.ttf",
        ]
        if bold
        else [
            r"C:\Windows\Fonts\segoeui.ttf",
            r"C:\Windows\Fonts\arial.ttf",
            r"C:\Windows\Fonts\calibri.ttf",
        ]
    )
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def fit_cover(img: Image.Image, target_w: int, target_h: int) -> Image.Image:
    src_ratio = img.width / img.height
    dst_ratio = target_w / target_h
    if src_ratio > dst_ratio:
        new_w = int(img.height * dst_ratio)
        left = (img.width - new_w) // 2
        img = img.crop((left, 0, left + new_w, img.height))
    else:
        new_h = int(img.width / dst_ratio)
        top = (img.height - new_h) // 2
        img = img.crop((0, top, img.width, top + new_h))
    return img.resize((target_w, target_h), Image.Resampling.LANCZOS)


def fit_contain(img: Image.Image, target_w: int, target_h: int, bg=NAVY) -> Image.Image:
    scale = min(target_w / img.width, target_h / img.height)
    nw, nh = int(img.width * scale), int(img.height * scale)
    resized = img.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (target_w, target_h), bg)
    canvas.paste(resized, ((target_w - nw) // 2, (target_h - nh) // 2))
    return canvas


def draw_rounded_rect(draw: ImageDraw.ImageDraw, xy, radius: int, fill, outline=None, width=1):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def build_dual_pin(filename: str, tag: str, headline: str, subline: str, hero_path: Path, chart_path: Path, cta: str):
    canvas = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, W, 10], fill=GOLD)

    f_tag = load_font(24, bold=True)
    tag_text = tag.upper()
    tb = draw.textbbox((0, 0), tag_text, font=f_tag)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    pill_x0 = (W - (tw + 44)) // 2
    draw_rounded_rect(draw, [pill_x0, 38, pill_x0 + tw + 44, 38 + th + 20], 24, fill=GOLD)
    draw.text((pill_x0 + 22, 46), tag_text, font=f_tag, fill=NAVY)

    f_head = load_font(52, bold=True)
    lines = textwrap.wrap(headline, width=26)
    y = 108
    for line in lines[:3]:
        bb = draw.textbbox((0, 0), line, font=f_head)
        draw.text(((W - (bb[2] - bb[0])) // 2, y), line, font=f_head, fill=WHITE)
        y += 64

    f_sub = load_font(25, bold=False)
    sb = draw.textbbox((0, 0), subline, font=f_sub)
    draw.text(((W - (sb[2] - sb[0])) // 2, y + 6), subline, font=f_sub, fill=MUTED)

    pad = 44
    inner_w = W - pad * 2
    hero_top = 345
    hero_h = 465
    hero = fit_cover(Image.open(hero_path).convert("RGB"), inner_w, hero_h)
    draw_rounded_rect(draw, [pad - 3, hero_top - 3, pad + inner_w + 3, hero_top + hero_h + 3], 18, fill=SLATE, outline=BORDER, width=2)
    canvas.paste(hero, (pad, hero_top))

    chart_top = hero_top + hero_h + 26
    chart_h = 485
    chart = fit_contain(Image.open(chart_path).convert("RGB"), inner_w, chart_h, bg=(11, 18, 32))
    draw_rounded_rect(draw, [pad - 3, chart_top - 3, pad + inner_w + 3, chart_top + chart_h + 3], 18, fill=(11, 18, 32), outline=GOLD, width=2)
    canvas.paste(chart, (pad, chart_top))

    cta_top = chart_top + chart_h + 28
    draw_rounded_rect(draw, [pad, cta_top, W - pad, cta_top + 74], 16, fill=GOLD)
    f_cta = load_font(28, bold=True)
    cb = draw.textbbox((0, 0), cta, font=f_cta)
    cw, ch = cb[2] - cb[0], cb[3] - cb[1]
    draw.text(((W - cw) // 2, cta_top + (74 - ch) // 2 - 3), cta, font=f_cta, fill=NAVY)

    f_foot = load_font(21, bold=False)
    foot = "quant-value-desk.github.io/global_engine_en"
    fb = draw.textbbox((0, 0), foot, font=f_foot)
    draw.text(((W - (fb[2] - fb[0])) // 2, H - 52), foot, font=f_foot, fill=MUTED)

    out_path = OUT / filename
    canvas.save(out_path, "PNG", optimize=True)
    print(f"Saved {out_path.name} ({out_path.stat().st_size // 1024} KB)")


def build_webtoon_pin(filename: str, tag: str, headline: str, subline: str, webtoon_path: Path, cta: str):
    canvas = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, W, 10], fill=GOLD)

    f_tag = load_font(24, bold=True)
    tag_text = tag.upper()
    tb = draw.textbbox((0, 0), tag_text, font=f_tag)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    pill_x0 = (W - (tw + 44)) // 2
    draw_rounded_rect(draw, [pill_x0, 36, pill_x0 + tw + 44, 36 + th + 20], 24, fill=GOLD)
    draw.text((pill_x0 + 22, 44), tag_text, font=f_tag, fill=NAVY)

    f_head = load_font(52, bold=True)
    lines = textwrap.wrap(headline, width=26)
    y = 104
    for line in lines[:3]:
        bb = draw.textbbox((0, 0), line, font=f_head)
        draw.text(((W - (bb[2] - bb[0])) // 2, y), line, font=f_head, fill=WHITE)
        y += 64

    f_sub = load_font(25, bold=False)
    sb = draw.textbbox((0, 0), subline, font=f_sub)
    draw.text(((W - (sb[2] - sb[0])) // 2, y + 6), subline, font=f_sub, fill=MUTED)

    pad = 40
    inner_w = W - pad * 2
    box_top = 335
    box_h = 985
    wt = fit_contain(Image.open(webtoon_path).convert("RGB"), inner_w, box_h, bg=(255, 255, 255))
    draw_rounded_rect(draw, [pad - 3, box_top - 3, pad + inner_w + 3, box_top + box_h + 3], 18, fill=(255, 255, 255), outline=GOLD, width=2)
    canvas.paste(wt, (pad, box_top))

    cta_top = box_top + box_h + 26
    draw_rounded_rect(draw, [pad, cta_top, W - pad, cta_top + 74], 16, fill=GOLD)
    f_cta = load_font(28, bold=True)
    cb = draw.textbbox((0, 0), cta, font=f_cta)
    cw, ch = cb[2] - cb[0], cb[3] - cb[1]
    draw.text(((W - cw) // 2, cta_top + (74 - ch) // 2 - 3), cta, font=f_cta, fill=NAVY)

    f_foot = load_font(21, bold=False)
    foot = "quant-value-desk.github.io/global_engine_en"
    fb = draw.textbbox((0, 0), foot, font=f_foot)
    draw.text(((W - (fb[2] - fb[0])) // 2, H - 52), foot, font=f_foot, fill=MUTED)

    out_path = OUT / filename
    canvas.save(out_path, "PNG", optimize=True)
    print(f"Saved {out_path.name} ({out_path.stat().st_size // 1024} KB)")


def build_checklist_pin(filename: str, tag: str, headline: str, subline: str, hero_path: Path, bullets: list[str], cta: str):
    canvas = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, W, 10], fill=GOLD)

    f_tag = load_font(24, bold=True)
    tag_text = tag.upper()
    tb = draw.textbbox((0, 0), tag_text, font=f_tag)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    pill_x0 = (W - (tw + 44)) // 2
    draw_rounded_rect(draw, [pill_x0, 38, pill_x0 + tw + 44, 38 + th + 20], 24, fill=GOLD)
    draw.text((pill_x0 + 22, 46), tag_text, font=f_tag, fill=NAVY)

    f_head = load_font(52, bold=True)
    lines = textwrap.wrap(headline, width=26)
    y = 108
    for line in lines[:3]:
        bb = draw.textbbox((0, 0), line, font=f_head)
        draw.text(((W - (bb[2] - bb[0])) // 2, y), line, font=f_head, fill=WHITE)
        y += 64

    f_sub = load_font(25, bold=False)
    sb = draw.textbbox((0, 0), subline, font=f_sub)
    draw.text(((W - (sb[2] - sb[0])) // 2, y + 6), subline, font=f_sub, fill=MUTED)

    pad = 44
    inner_w = W - pad * 2
    hero_top = 345
    hero_h = 460
    hero = fit_cover(Image.open(hero_path).convert("RGB"), inner_w, hero_h)
    draw_rounded_rect(draw, [pad - 3, hero_top - 3, pad + inner_w + 3, hero_top + hero_h + 3], 18, fill=SLATE, outline=BORDER, width=2)
    canvas.paste(hero, (pad, hero_top))

    card_top = hero_top + hero_h + 26
    card_h = 490
    draw_rounded_rect(draw, [pad, card_top, W - pad, card_top + card_h], 18, fill=(19, 29, 48), outline=GOLD, width=2)
    f_card_title = load_font(28, bold=True)
    draw.text((pad + 32, card_top + 26), "QUICK BUYER CHECKLIST", font=f_card_title, fill=GOLD)
    f_bul = load_font(27, bold=False)
    by = card_top + 82
    for idx, b in enumerate(bullets[:5], start=1):
        wrapped = textwrap.wrap(f"{idx}. {b}", width=44)
        for wl in wrapped:
            draw.text((pad + 32, by), wl, font=f_bul, fill=WHITE)
            by += 36
        by += 10

    cta_top = card_top + card_h + 28
    draw_rounded_rect(draw, [pad, cta_top, W - pad, cta_top + 74], 16, fill=GOLD)
    f_cta = load_font(28, bold=True)
    cb = draw.textbbox((0, 0), cta, font=f_cta)
    cw, ch = cb[2] - cb[0], cb[3] - cb[1]
    draw.text(((W - cw) // 2, cta_top + (74 - ch) // 2 - 3), cta, font=f_cta, fill=NAVY)

    f_foot = load_font(21, bold=False)
    foot = "quant-value-desk.github.io/global_engine_en"
    fb = draw.textbbox((0, 0), foot, font=f_foot)
    draw.text(((W - (fb[2] - fb[0])) // 2, H - 52), foot, font=f_foot, fill=MUTED)

    out_path = OUT / filename
    canvas.save(out_path, "PNG", optimize=True)
    print(f"Saved {out_path.name} ({out_path.stat().st_size // 1024} KB)")


def main():
    # --- DAY 2 QUEUE (4 Pins: 3 Track B + 1 Track A) ---
    build_webtoon_pin(
        "pin_07_ecoflow_4panel_webtoon.png",
        "Home Blackout Comic",
        "Why 1,024Wh Batteries Die Early in a Blackout",
        "Inverter loss + 15W AC idle drain in 4 panels",
        ASSETS / "webtoons" / "webtoon_4panel_ecoflow_inverter.png",
        "TRY FREE 120V AC RUNTIME CALCULATOR  ->",
    )
    build_webtoon_pin(
        "pin_08_4k_macos_4panel_webtoon.png",
        "MacBook Monitor Comic",
        "Why MacBook Coders Regret Buying 27\" 1440p",
        "The macOS HiDPI scaling trap explained in 4 panels",
        ASSETS / "webtoons" / "webtoon_4panel_4k_macos.png",
        "READ 27\" 4K VS QHD BUYER GUIDE  ->",
    )
    build_webtoon_pin(
        "pin_09_m5_ram_tax_webtoon.png",
        "Apple RAM Tax Comic",
        "The $200 Apple RAM Tax vs a 32GB Mini PC",
        "Why 16GB fills up fast on Docker & Chrome",
        ASSETS / "webtoons" / "webtoon_4panel_m5_ram_tax.png",
        "COMPARE M5 VS MINI PC VALUE SCORE  ->",
    )
    build_dual_pin(
        "pin_10_lly_glp1_moat.png",
        "US Pharma Research (NFA)",
        "Eli Lilly ($LLY): +38.6% Growth & GLP-1 Moat",
        "27.3x forward P/E & obesity pipeline valuation math",
        ASSETS / "comics" / "comic_lly_glp1_industry.jpg",
        ASSETS / "charts" / "chart_lly_glp1_valuation.png",
        "STRESS-TEST $LLY WITH P/E SIMULATOR  ->",
    )

    # --- DAY 3 QUEUE (4 Pins: 3 Track B + 1 Track A) ---
    build_dual_pin(
        "pin_11_power_calc_tool.png",
        "Free Home Office Tool",
        "Free Portable Power Station Runtime Calculator",
        "Calculate real 120V AC hours for EcoFlow, Anker & Jackery",
        ASSETS / "devto_cover_calculators.jpg",
        ASSETS / "charts" / "chart_ecoflow_real_runtime.png",
        "OPEN FREE CALCULATOR (NO LOGIN)  ->",
    )
    build_checklist_pin(
        "pin_12_lg_vs_dell_4k_monitors.png",
        "4K USB-C Monitor Battle",
        "LG 27UP850K vs Dell S2725QC: Best 4K Under $400",
        "Single-cable USB-C PD, 163 PPI text & stand compared",
        ASSETS / "comics" / "comic_4k_monitor.jpg",
        [
            "LG 27UP850K: 96W USB-C PD + hardware calibration",
            "Dell S2725QC: 120Hz smooth scrolling + 65W USB-C",
            "Both hit crisp 163 PPI for macOS HiDPI Retina text",
            "Skip 1440p QHD if your desk is 80% code & reading",
            "Check single-cable wattage for 15\"/16\" laptops",
        ],
        "READ FULL LG VS DELL 4K COMPARISON  ->",
    )
    build_checklist_pin(
        "pin_13_m5_13_vs_15_inch.png",
        "MacBook Air M5 Buyer Guide",
        "MacBook Air M5 13\" vs 15\": Which Size Wins?",
        "Weight (2.7 vs 3.3 lbs), split-screen & price math",
        ASSETS / "comics" / "comic_m5_vs_minipc.jpg",
        [
            "13-inch (2.7 lbs): Best if you use an external 4K monitor",
            "15-inch (3.3 lbs): +25% screen area for side-by-side code",
            "Price gap ($200): Better spent on 24GB RAM if desk-docked",
            "6-speaker audio + larger trackpad on the 15-inch model",
            "Run our free USD/lbs calculator before choosing",
        ],
        "COMPARE 13\" VS 15\" VALUE SCORES  ->",
    )
    build_dual_pin(
        "pin_14_cbll_medtech_breakout.png",
        "MedTech Stock Data (NFA)",
        "Ceribell ($CBLL): 89.8% Gross Margin AI EEG",
        "Software-grade hospital margins & valuation range",
        ASSETS / "comics" / "comic_cbll_eeg.jpg",
        ASSETS / "charts" / "chart_cbll_medtech_breakout.png",
        "VIEW $CBLL FUNDAMENTALS & P/S MODEL  ->",
    )

    # --- DAY 4 QUEUE (4 Pins: 3 Track B + 1 Track A) ---
    build_checklist_pin(
        "pin_15_usbc_desk_setup.png",
        "Single-Cable Desk Setup",
        "100W GaN Charger & USB-C Hub Checklist (2026)",
        "Stop losing 15W to passthrough & 60W cable traps",
        ASSETS / "comics" / "comic_webtoon_desk.jpg",
        [
            "Buy a 100W GaN brick so your laptop still gets 85W",
            "Verify 100W E-Marker cables (cheap ones cap at 60W)",
            "Avoid 5Gbps hubs that drop 4K monitors to 30Hz lag",
            "Need dual 4K60 + NVMe SSD? Jump to Thunderbolt 4",
            "Budget $55-$70 once instead of replacing $20 dongles",
        ],
        "READ FULL USB-C & 100W GAN GUIDE  ->",
    )
    build_checklist_pin(
        "pin_16_ryzen_minipc_5_traps.png",
        "Mini PC Buyer Checklist",
        "5 Traps When Buying a Ryzen Mini PC in 2026",
        "Avoid thermal throttling, fake specs & loud fans",
        ASSETS / "og_tech_m5_minipc.jpg",
        [
            "Trap 1: Single-channel RAM cuts Ryzen iGPU speed ~30%",
            "Trap 2: Tiny fans scream under sustained 45W+ loads",
            "Trap 3: Missing USB4 / 2.5GbE limits desk expansion",
            "Trap 4: Soldered LPDDR vs upgradeable SO-DIMM slots",
            "Trap 5: No-name SSDs & weak US warranty coverage",
        ],
        "READ ALL 5 MINI PC TRAPS & FIXES  ->",
    )
    build_checklist_pin(
        "pin_17_75pct_mech_keyboard.png",
        "Home Office Keyboard Guide",
        "75% Mechanical Keyboard Guide for Quiet Coding",
        "Gasket mount, hot-swap switches & wrist ergonomics",
        ASSETS / "comics" / "comic_webtoon_desk.jpg",
        [
            "75% layout keeps arrow + F-keys while saving mouse space",
            "Gasket mount + PORON foam kills hollow desk ping",
            "Pick tactile or silent linear switches for Zoom calls",
            "Hot-swappable PCB lets you swap switches in minutes",
            "Check VIA / QMK support for Mac & Windows keymaps",
        ],
        "READ ERGONOMIC 75% KEYBOARD GUIDE  ->",
    )
    build_webtoon_pin(
        "pin_18_msci_4panel_webtoon.png",
        "Investing Moat Comic (NFA)",
        "The $22.8T Wall Street Tollbooth Explained ($MSCI)",
        "Why index licensing prints 82%+ gross margins",
        ASSETS / "webtoons" / "webtoon_4panel_msci_tollbooth.png",
        "READ $MSCI MOAT & FAIR VALUE DATA  ->",
    )

    queue = [
        # Day 2 (Dec 3)
        {
            "day": "Day 2",
            "status": "queued",
            "file": "pin_07_ecoflow_4panel_webtoon.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "Why 1,024Wh Portable Power Stations Die Early in a Blackout (4-Panel Guide)",
            "description": "Don't divide battery Wh by watts! This 4-panel visual explains how 120V AC inverter loss (~18%) and 15W standby drain cut real home-office backup runtime. Includes our free browser runtime calculator. #BackupPower #EcoFlow #HomeOffice #PrepperGear",
            "url": f"{BASE_URL}/posts/ecoflow-delta-2-honest-review-runtime.html",
        },
        {
            "day": "Day 2",
            "status": "queued",
            "file": "pin_08_4k_macos_4panel_webtoon.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "Why MacBook Coders Regret Buying a 27-Inch 1440p Monitor (4-Panel Guide)",
            "description": "macOS HiDPI scaling makes 27-inch 1440p QHD (109 PPI) text look fuzzy compared to 27-inch 4K (163 PPI). See the 4-panel breakdown and full monitor comparison before upgrading your desk. #MacBookSetup #4KMonitor #DeskSetup #HomeOffice",
            "url": f"{BASE_URL}/posts/4k-vs-qhd-monitor-guide.html",
        },
        {
            "day": "Day 2",
            "status": "queued",
            "file": "pin_09_m5_ram_tax_webtoon.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "The $200 Apple RAM Tax vs a $749 32GB Ryzen Mini PC (4-Panel Breakdown)",
            "description": "Running Docker, Chrome, and VS Code on 16GB? Compare Apple's RAM upgrade pricing against a 32GB/1TB Ryzen Mini PC using our free Price-to-Performance calculator. #MiniPC #MacBookAir #TechValue #DeskSetup",
            "url": f"{BASE_URL}/posts/m5-macbook-air-vs-ryzen-mini-pc.html",
        },
        {
            "day": "Day 2",
            "status": "queued",
            "file": "pin_10_lly_glp1_moat.png",
            "board": "US Stocks & Valuation Models",
            "title": "Eli Lilly ($LLY) at 27.3x Forward P/E: GLP-1 Market Share & Valuation Math",
            "description": "Inside Eli Lilly's +38.6% YoY growth, Zepbound/Mounjaro US share, and Bear/Base/Bull fair value scenarios. Stress-test multiples with our free browser P/E simulator. Educational research only (Not Financial Advice). #USStocks #StockAnalysis #ValueInvesting #Investing",
            "url": f"{BASE_URL}/posts/lly-valuation-analysis.html",
        },
        # Day 3 (Dec 4)
        {
            "day": "Day 3",
            "status": "queued",
            "file": "pin_11_power_calc_tool.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "Free Portable Power Station Runtime Calculator (EcoFlow, Anker, Jackery)",
            "description": "Calculate realistic 120V AC runtime for your home office desk, Wi-Fi router, or fridge after inverter efficiency, AC idle draw, and freezing winter temperatures. 100% free browser tool with no login. #PowerStation #HomeBackup #EmergencyPrep #HomeOffice",
            "url": f"{BASE_URL}/widgets/power_station_calc_en.html",
        },
        {
            "day": "Day 3",
            "status": "queued",
            "file": "pin_12_lg_vs_dell_4k_monitors.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "LG 27UP850K vs Dell S2725QC: Best 27-Inch 4K USB-C Monitor Under $400",
            "description": "96W USB-C power delivery vs 120Hz smooth scrolling! Compare the LG 27UP850K and Dell S2725QC side-by-side for MacBook Air, coding, and single-cable home office desks. #4KMonitor #DeskSetup #HomeOfficeTech #MacBookAccessories",
            "url": f"{BASE_URL}/posts/lg-27up850k-vs-dell-s2725qc-monitor.html",
        },
        {
            "day": "Day 3",
            "status": "queued",
            "file": "pin_13_m5_13_vs_15_inch.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "MacBook Air M5 13-Inch vs 15-Inch: Weight, Screen Space & Value Guide",
            "description": "Should you pay $200 more for the 15-inch MacBook Air M5 or upgrade RAM on the 13-inch? Real lbs weight, split-screen productivity, and desk-docked value math. #MacBookAir #LaptopGuide #RemoteWork #TechSetup",
            "url": f"{BASE_URL}/posts/m5-macbook-air-13-vs-15-guide.html",
        },
        {
            "day": "Day 3",
            "status": "queued",
            "file": "pin_14_cbll_medtech_breakout.png",
            "board": "US Stocks & Valuation Models",
            "title": "Ceribell ($CBLL): 89.8% Gross Margin MedTech AI EEG Fundamentals & Valuation",
            "description": "How a $1.1B hospital MedTech company achieves software-grade 89.8% gross margins with recurring point-of-care EEG consumables. Full fundamental breakdown and valuation model (Not Financial Advice). #StockMarket #MedTech #GrowthStocks #Investing",
            "url": f"{BASE_URL}/posts/cbll-valuation-analysis.html",
        },
        # Day 4 (Dec 5)
        {
            "day": "Day 4",
            "status": "queued",
            "file": "pin_15_usbc_desk_setup.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "100W GaN Charger & USB-C Hub Checklist: Fix 4K 30Hz Lag & Slow Charging",
            "description": "Avoid the 15W passthrough tax and 60W non-E-Marker cable trap. Complete single-cable Thunderbolt 4, 10Gbps USB-C hub, and 100W GaN charger checklist for clean desks. #DeskSetup #USBC #GaNCharger #HomeOffice",
            "url": f"{BASE_URL}/posts/thunderbolt-dock-gan-charger-guide.html",
        },
        {
            "day": "Day 4",
            "status": "queued",
            "file": "pin_16_ryzen_minipc_5_traps.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "5 Traps When Buying a Ryzen Mini PC in 2026 (Spec Checklist Before Buying)",
            "description": "Don't get burned by single-channel RAM, noisy thermal fans, or missing USB4 ports. Use this 5-point Ryzen Mini PC buyer checklist before ordering your compact desktop. #MiniPC #PCSetup #HomeOffice #TechBuyingGuide",
            "url": f"{BASE_URL}/posts/minipc-buying-checklist-guide.html",
        },
        {
            "day": "Day 4",
            "status": "queued",
            "file": "pin_17_75pct_mech_keyboard.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "75% Mechanical Keyboard Guide: Quiet Gasket-Mount Picks for Work & Coding",
            "description": "Why the 75% layout is the sweet spot for programmers and remote workers—keeping arrow keys while saving mouse space. Gasket mount, quiet switch, and ergonomic checklist. #MechanicalKeyboard #DeskSetup #HomeOffice #CodingSetup",
            "url": f"{BASE_URL}/posts/coding-keyboard-ergonomic-guide.html",
        },
        {
            "day": "Day 4",
            "status": "queued",
            "file": "pin_18_msci_4panel_webtoon.png",
            "board": "US Stocks & Valuation Models",
            "title": "The $22.8T Wall Street Tollbooth Explained in 4 Panels: MSCI ($MSCI) Moat",
            "description": "How MSCI earns recurring basis-point fees on trillions tracked to its global indexes with 82%+ gross margins. Visual 4-panel moat breakdown + fair value calculator (Not Financial Advice). #ValueInvesting #USStocks #StockAnalysis #Finance",
            "url": f"{BASE_URL}/posts/msci-valuation-analysis.html",
        },
    ]

    qpath = OUT / "pin_queue.json"
    qpath.write_text(json.dumps(queue, indent=2), encoding="utf-8")
    print(f"Wrote {qpath.name} with {len(queue)} queued pins (Days 2-4).")


if __name__ == "__main__":
    main()
