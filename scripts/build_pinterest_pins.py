"""Build 1000x1500 (2:3 vertical) high-CTR Pinterest Pin PNGs from existing assets."""
from pathlib import Path
import textwrap
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"C:\Projects\global_engine_en")
ASSETS = ROOT / "docs" / "assets"
OUT = ASSETS / "pins"
OUT.mkdir(parents=True, exist_ok=True)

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

    # Top gold bar
    draw.rectangle([0, 0, W, 10], fill=GOLD)

    # Category pill
    f_tag = load_font(24, bold=True)
    tag_text = tag.upper()
    tb = draw.textbbox((0, 0), tag_text, font=f_tag)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    pill_x0 = (W - (tw + 44)) // 2
    draw_rounded_rect(draw, [pill_x0, 38, pill_x0 + tw + 44, 38 + th + 20], 24, fill=GOLD)
    draw.text((pill_x0 + 22, 46), tag_text, font=f_tag, fill=NAVY)

    # Headline (2-3 lines centered)
    f_head = load_font(54, bold=True)
    lines = textwrap.wrap(headline, width=26)
    y = 108
    for line in lines[:3]:
        bb = draw.textbbox((0, 0), line, font=f_head)
        lw = bb[2] - bb[0]
        draw.text(((W - lw) // 2, y), line, font=f_head, fill=WHITE)
        y += 66

    # Subline
    f_sub = load_font(26, bold=False)
    sb = draw.textbbox((0, 0), subline, font=f_sub)
    sw = sb[2] - sb[0]
    draw.text(((W - sw) // 2, y + 6), subline, font=f_sub, fill=MUTED)

    # Hero image frame
    pad = 44
    inner_w = W - pad * 2
    hero_top = 345
    hero_h = 465
    hero = fit_cover(Image.open(hero_path).convert("RGB"), inner_w, hero_h)
    draw_rounded_rect(draw, [pad - 3, hero_top - 3, pad + inner_w + 3, hero_top + hero_h + 3], 18, fill=SLATE, outline=BORDER, width=2)
    canvas.paste(hero, (pad, hero_top))

    # Chart frame
    chart_top = hero_top + hero_h + 26
    chart_h = 485
    chart = fit_contain(Image.open(chart_path).convert("RGB"), inner_w, chart_h, bg=(11, 18, 32))
    draw_rounded_rect(draw, [pad - 3, chart_top - 3, pad + inner_w + 3, chart_top + chart_h + 3], 18, fill=(11, 18, 32), outline=GOLD, width=2)
    canvas.paste(chart, (pad, chart_top))

    # Bottom CTA pill & domain footer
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

    f_head = load_font(54, bold=True)
    lines = textwrap.wrap(headline, width=26)
    y = 104
    for line in lines[:3]:
        bb = draw.textbbox((0, 0), line, font=f_head)
        draw.text(((W - (bb[2] - bb[0])) // 2, y), line, font=f_head, fill=WHITE)
        y += 66

    f_sub = load_font(26, bold=False)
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


def main():
    build_dual_pin(
        "pin_01_ecoflow_runtime.png",
        "Home Backup Power & UPS",
        "1,024Wh Power Station? Why You Won't Get 8.5 Hours",
        "Real 120V AC inverter efficiency + 15W standby math",
        ASSETS / "comics" / "comic_ecoflow_blackout.jpg",
        ASSETS / "charts" / "chart_ecoflow_real_runtime.png",
        "TRY FREE 120V AC RUNTIME CALCULATOR  ->",
    )
    build_dual_pin(
        "pin_02_4k_vs_qhd_monitor.png",
        "Home Office Monitor Guide",
        "27\" 4K vs QHD 144Hz: Why macOS Text Looks Blurry",
        "163 PPI vs 109 PPI scaling math before you buy",
        ASSETS / "comics" / "comic_4k_monitor.jpg",
        ASSETS / "charts" / "chart_4k_vs_qhd_ppi.png",
        "OPEN MONITOR PPI & VALUE CALCULATOR  ->",
    )
    build_dual_pin(
        "pin_03_m5_vs_minipc.png",
        "Tech Value Breakdown",
        "$999 MacBook Air M5 vs $749 32GB Mini PC",
        "Real 3-year cost & Apple RAM upgrade tax compared",
        ASSETS / "comics" / "comic_m5_vs_minipc.jpg",
        ASSETS / "charts" / "chart_m5_vs_minipc.png",
        "COMPARE HARDWARE VALUE SCORES FREE  ->",
    )
    build_webtoon_pin(
        "pin_04_usbc_100w_trap.png",
        "USB-C & Desk Setup Trap",
        "The $20 USB-C Hub Trap: Why Cheap Dongles Fail",
        "4K 30Hz lag, SSD drops, and the 100W passthrough rule",
        ASSETS / "webtoons" / "webtoon_4panel_usbc_trap.png",
        "READ 100W GAN & E-MARKER CHECKLIST  ->",
    )
    build_dual_pin(
        "pin_05_abnb_netcash.png",
        "US Stock Fundamentals (NFA)",
        "Airbnb ($ABNB): $10.1B Net Cash & 86.6% Margin",
        "Why headline P/E hides Airbnb's cash-adjusted valuation",
        ASSETS / "comics" / "comic_abnb_netcash.jpg",
        ASSETS / "charts" / "chart_abnb_margins_valuation.png",
        "STRESS-TEST WITH FREE P/E SIMULATOR  ->",
    )
    build_dual_pin(
        "pin_06_msci_tollbooth.png",
        "US Stock Moat Analysis (NFA)",
        "The $22.8 Trillion Wall Street Tollbooth ($MSCI)",
        "82.6% gross margin & institutional indexing lock-in",
        ASSETS / "comics" / "comic_msci_tollbooth.jpg",
        ASSETS / "charts" / "chart_msci_moat_valuation.png",
        "VIEW FULL DATA & FAIR VALUE MODEL  ->",
    )


if __name__ == "__main__":
    main()
