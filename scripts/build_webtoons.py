import os
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = r"C:\Projects\global_engine_en\docs\assets\webtoons"
os.makedirs(OUT_DIR, exist_ok=True)

NAVY = (15, 23, 42)
GOLD = (212, 175, 86)
WHITE = (255, 255, 255)
INK = (15, 23, 42)
BORDER = (15, 23, 42)
BG = (248, 250, 252)


def load_font(size, bold=True):
    candidates = [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\calibrib.ttf" if bold else r"C:\Windows\Fonts\calibri.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def wrap_text(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        bbox = draw.textbbox((0, 0), test, font=font)
        if bbox[2] - bbox[0] <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def build_4panel_webtoon(src_path, out_name, title, subtitle, captions, trim_boxes):
    src = Image.open(src_path).convert("RGB")
    sw, sh = src.size

    # Crop each of the 4 panels cleanly using fractional boxes (x0, y0, x1, y1)
    panels = []
    for (x0, y0, x1, y1) in trim_boxes:
        crop = src.crop((int(sw * x0), int(sh * y0), int(sw * x1), int(sh * y1)))
        panels.append(crop.resize((540, 440), Image.Resampling.LANCZOS))

    pad = 28
    gutter = 24
    header_h = 112
    footer_h = 44
    cap_h = 88
    pw, ph = 540, 440
    cell_h = ph + cap_h

    canvas_w = pad * 2 + pw * 2 + gutter
    canvas_h = header_h + pad + cell_h * 2 + gutter + pad + footer_h
    canvas = Image.new("RGB", (canvas_w, canvas_h), BG)
    draw = ImageDraw.Draw(canvas)

    # Top dark navy comic header
    draw.rectangle([0, 0, canvas_w, header_h], fill=NAVY)
    draw.rectangle([0, header_h - 5, canvas_w, header_h], fill=GOLD)
    f_kicker = load_font(17, bold=True)
    f_title = load_font(34, bold=True)
    f_sub = load_font(18, bold=False)
    f_cap = load_font(22, bold=True)
    f_badge = load_font(18, bold=True)
    f_foot = load_font(15, bold=True)

    draw.text((pad, 14), "QUANT VALUE DESK  |  4-PANEL DEV & MARKET COMICS", fill=GOLD, font=f_kicker)
    draw.text((pad, 40), title, fill=WHITE, font=f_title)
    draw.text((pad, 82), subtitle, fill=(203, 213, 225), font=f_sub)

    positions = [
        (pad, header_h + pad),
        (pad + pw + gutter, header_h + pad),
        (pad, header_h + pad + cell_h + gutter),
        (pad + pw + gutter, header_h + pad + cell_h + gutter),
    ]

    for idx, ((px, py), panel_img, cap_text) in enumerate(zip(positions, panels, captions), start=1):
        # Outer comic border
        draw.rectangle([px - 3, py - 3, px + pw + 3, py + cell_h + 3], fill=BORDER)
        canvas.paste(panel_img, (px, py))

        # Panel number badge (top-left)
        draw.rectangle([px + 10, py + 10, px + 44, py + 44], fill=NAVY, outline=GOLD, width=2)
        draw.text((px + 21, py + 15), str(idx), fill=GOLD, font=f_badge)

        # Clean white caption strip directly below art
        cap_y = py + ph
        draw.rectangle([px, cap_y, px + pw, cap_y + cap_h], fill=WHITE)
        draw.line([px, cap_y, px + pw, cap_y], fill=BORDER, width=3)

        lines = wrap_text(draw, cap_text, f_cap, pw - 34)
        total_th = len(lines) * 28
        ty = cap_y + (cap_h - total_th) // 2 - 2
        for line in lines:
            bbox = draw.textbbox((0, 0), line, font=f_cap)
            lw = bbox[2] - bbox[0]
            draw.text((px + (pw - lw) // 2, ty), line, fill=INK, font=f_cap)
            ty += 28

    # Footer
    fy = canvas_h - footer_h
    draw.rectangle([0, fy, canvas_w, canvas_h], fill=NAVY)
    draw.text((pad, fy + 12), "Free Interactive Calculators & Guides: quant-value-desk.github.io/global_engine_en", fill=GOLD, font=f_foot)

    out_path = os.path.join(OUT_DIR, out_name)
    canvas.save(out_path, format="PNG", optimize=True)
    print("WROTE WEBTOON:", out_path, os.path.getsize(out_path))


if __name__ == "__main__":
    art_dir = r"C:\Users\sanghyun\.gemini\antigravity\brain\570aae9f-e33a-4bf3-8177-f6a5ebc89036"

    # Webtoon 1: The $20 USB-C Hub Trap (using anatomically clean v2)
    build_4panel_webtoon(
        os.path.join(art_dir, "usbc_hub_comic_4panel_v2_1796101662428.jpg"),
        "webtoon_4panel_usbc_trap.png",
        "THE $20 USB-C DONGLE TRAP",
        "Why buying cheap 5Gbps hubs always ends up costing you twice",
        [
            '"Saved $40 on this $20 hub. Pure genius."',
            '"Wait... why is my 4K mouse lagging at 30Hz?!"',
            '"MY SSD JUST EJECTED - AND IT\'S BURNING HOT!"',
            '"Ordering the $55 10Gbps hub anyway. Total: $75."'
        ],
        [
            (0.025, 0.025, 0.485, 0.485),
            (0.515, 0.025, 0.975, 0.485),
            (0.025, 0.515, 0.485, 0.975),
            (0.515, 0.515, 0.975, 0.975),
        ],
    )

    # Webtoon 3: 27-Inch 1440p vs 4K on macOS
    build_4panel_webtoon(
        os.path.join(art_dir, "macbook_4k_monitor_comic_notext_1796102180363.jpg"),
        "webtoon_4panel_4k_macos.png",
        "1440p ON macOS: THE 109 PPI TRAP",
        "Why MacBook coders switch from 27-inch QHD (109 PPI) to 4K (163 PPI)",
        [
            '"27-inch 1440p 144Hz for $249! Best dev bargain ever."',
            '"Wait... why does VS Code look slightly blurry?!"',
            '"macOS dropped subpixel smoothing?! 109 PPI isn\'t HiDPI!"',
            '"27-inch 4K (163 PPI) + one USB-C cable. Eyes saved."'
        ],
        [
            (0.025, 0.025, 0.485, 0.485),
            (0.515, 0.025, 0.975, 0.485),
            (0.025, 0.515, 0.485, 0.975),
            (0.515, 0.515, 0.975, 0.975),
        ],
    )

    # Webtoon 4: M5 MacBook Air RAM Tax vs 32GB Mini PC
    build_4panel_webtoon(
        os.path.join(art_dir, "mini_pc_ram_comic_4panel_fixed_1796103090107.jpg"),
        "webtoon_4panel_m5_ram_tax.png",
        "THE 32GB LAPTOP RAM UPGRADE TAX",
        "Why desk-bound Docker & LLM builders compare $999 laptops against $749 Mini PCs",
        [
            '"$999 M5 MacBook Air! Let me just bump it to 32GB RAM..."',
            '"WAIT... +$400 to $600 JUST FOR SOLDERED RAM & SSD?!"',
            '"Hold on... a 32GB DDR5 / 1TB Ryzen Mini PC is $749?!"',
            '"Double RAM, silent desk rig, and $250+ still in my pocket."'
        ],
        [
            (0.025, 0.025, 0.485, 0.485),
            (0.515, 0.025, 0.975, 0.485),
            (0.025, 0.515, 0.485, 0.975),
            (0.515, 0.515, 0.975, 0.975),
        ],
    )

    # Webtoon 5: MSCI Invisible Global ETF Tollbooth
    build_4panel_webtoon(
        os.path.join(art_dir, "msci_etf_fee_comic_v3_1796103103325.jpg"),
        "webtoon_4panel_msci_tollbooth.png",
        "THE INVISIBLE ETF TOLLBOOTH ($MSCI)",
        "How ~$22.8T in benchmarked assets creates an 82.9% gross margin moat",
        [
            '"Just buying my monthly global equity ETF on autopilot."',
            'Meanwhile: MSCI quietly collects a tiny recurring index fee.',
            '"Switch benchmarks? Rebalancing taxes & mandate rewrites? Nope!"',
            '"55.7% operating margins. 96.6% institutional ownership."'
        ],
        [
            (0.025, 0.025, 0.485, 0.485),
            (0.515, 0.025, 0.975, 0.485),
            (0.025, 0.515, 0.485, 0.975),
            (0.515, 0.515, 0.975, 0.975),
        ],
    )

    # Webtoon 6: EcoFlow DELTA 2 120V Inverter Loss vs USB-C Direct
    build_4panel_webtoon(
        os.path.join(art_dir, "blackout_power_station_comic_v3_1796112602327.jpg"),
        "webtoon_4panel_ecoflow_inverter.png",
        "THE 1,024Wh BLACKOUT RUNTIME TRAP",
        "Why 120V AC inverter loss + 20W idle drain kills backup batteries early",
        [
            '"Blackout! Good thing my 1,024Wh station runs 8.5 hrs!"',
            '"WAIT... RED BATTERY ALREADY?! TWO HOURS EARLY?!"',
            '"Oh... 18% AC inverter loss + 20W/hr AC idle drain!"',
            '"AC switch OFF -> 100W USB-C PD direct. Back to green."'
        ],
        [
            (0.025, 0.025, 0.485, 0.485),
            (0.515, 0.025, 0.975, 0.485),
            (0.025, 0.515, 0.485, 0.975),
            (0.515, 0.515, 0.975, 0.975),
        ],
    )

    # Webtoon 2: Trailing P/E vs Forward P/E ($LLY / High-Growth Compounder)
    build_4panel_webtoon(
        os.path.join(art_dir, "investor_4panel_comic_v3_1796101683398.jpg"),
        "webtoon_4panel_pe_trap.png",
        "TRAILING P/E vs. FORWARD P/E",
        "How +38.6% growth turns a 'scary' 45x stock into 27x forward earnings",
        [
            '"45x Trailing P/E?! Way too expensive. Hard pass!"',
            '"Hold on... +38.6% revenue growth & 83.9% margin?"',
            '"Wait... Forward P/E compresses straight to 27x?!"',
            '"Still waiting for a pullback... (Up +29% since.)"'
        ],
        [
            (0.022, 0.080, 0.488, 0.425),
            (0.512, 0.080, 0.978, 0.425),
            (0.022, 0.510, 0.488, 0.920),
            (0.512, 0.570, 0.978, 0.920),
        ],
    )
