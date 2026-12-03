"""Build Pro Full-Bleed 1080x1920 30fps Fast-Cut YouTube Shorts (Style A)
with word-synced 96px CapCut/Hormozi-style kinetic captions via edge-tts WordBoundary + ig-reel/ig-human verified scripts."""
import asyncio
import json
import re
import subprocess
import tempfile
from pathlib import Path
import edge_tts
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(r"C:\Projects\global_engine_en")
ASSETS = ROOT / "docs" / "assets"
OUT = ROOT / "shorts_en"
OUT.mkdir(parents=True, exist_ok=True)

FFMPEG = r"C:\Users\sanghyun\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin\ffmpeg.exe"
FFPROBE = r"C:\Users\sanghyun\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin\ffprobe.exe"
DETECT = r"C:\Users\sanghyun\.agents\skills\ig-human\detect.py"

W, H, FPS = 1080, 1920, 30
VOICE = "en-US-BrianNeural"
RATE = "+16%"

WHITE = (255, 255, 255)
GOLD = (255, 212, 59)
RED = (255, 77, 79)
CYAN = (56, 217, 255)
NAVY = (10, 16, 28)


def load_font(size: int) -> ImageFont.FreeTypeFont:
    for p in [
        r"C:\Windows\Fonts\seguibl.ttf",
        r"C:\Windows\Fonts\ariblk.ttf",
        r"C:\Windows\Fonts\impact.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf",
    ]:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def crop_webtoon_panel(webtoon_path: Path, panel_idx: int) -> Image.Image:
    """Extract a single clean artwork panel (1..4) from our 1160x1292 4-panel webtoon PNG (zero white caption bar)."""
    im = Image.open(webtoon_path).convert("RGB")
    boxes = {
        1: (32, 144, 564, 576),
        2: (596, 144, 1128, 576),
        3: (32, 696, 564, 1128),
        4: (596, 696, 1128, 1128),
    }
    return im.crop(boxes[panel_idx])


def make_fullbleed_frame(src: Image.Image, zoom: float, pan_x: float = 0.0, mode: str = "fullbleed") -> Image.Image:
    """Create a rich, edge-to-edge 1080x1920 frame with zero ugly black bars."""
    if mode == "fullbleed":
        # Full-bleed edge-to-edge 9:16 cover crop with smooth zoom & slight horizontal pan
        dst_r = W / H
        src_r = src.width / src.height
        if src_r > dst_r:
            base_h = src.height
            base_w = int(base_h * dst_r)
        else:
            base_w = src.width
            base_h = int(base_w / dst_r)
        cw = max(10, int(base_w / zoom))
        ch = max(10, int(base_h / zoom))
        max_dx = max(0, (src.width - cw) // 2)
        cx = src.width // 2 + int(max_dx * pan_x)
        cy = src.height // 2
        x0 = max(0, min(src.width - cw, cx - cw // 2))
        y0 = max(0, min(src.height - ch, cy - ch // 2))
        canvas = src.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.Resampling.LANCZOS)
    else:
        # Cinematic ambient blurred full-bleed backdrop + sharp zoomed hero centerpiece (great for wide charts / panels)
        bg = make_fullbleed_frame(src, zoom=1.15, mode="fullbleed").filter(ImageFilter.GaussianBlur(radius=28))
        # Darken backdrop slightly
        dark = Image.new("RGB", (W, H), (8, 12, 22))
        canvas = Image.blend(bg, dark, 0.55)
        target_w = int(W * 0.96)
        scale = (target_w / src.width) * zoom
        nw, nh = int(src.width * scale), int(src.height * scale)
        fg = src.resize((nw, nh), Image.Resampling.LANCZOS)
        # Center crop fg if wider than W
        if nw > W:
            lx = (nw - W) // 2
            fg = fg.crop((lx, 0, lx + W, nh))
            nw = W
        y_center = 830
        y_top = max(210, y_center - nh // 2)
        canvas.paste(fg, ((W - nw) // 2, y_top))

    # Top & bottom smooth cinematic dark vignette so giant white/gold typography ALWAYS pops
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for y in range(0, 440, 4):
        alpha = int(175 * (1.0 - y / 440.0))
        od.rectangle([0, y, W, y + 4], fill=(5, 8, 16, alpha))
    for y in range(1060, H, 4):
        alpha = int(210 * min(1.0, (y - 1060) / 520.0))
        od.rectangle([0, y, W, y + 4], fill=(5, 8, 16, alpha))
    return Image.alpha_composite(canvas.convert("RGBA"), overlay).convert("RGB")


def draw_stroke_text(draw: ImageDraw.ImageDraw, pos: tuple[int, int], text: str, font: ImageFont.FreeTypeFont, fill, stroke_w: int = 8):
    x, y = pos
    # Drop shadow
    draw.text((x + 4, y + 6), text, font=font, fill=(0, 0, 0), stroke_width=stroke_w, stroke_fill=(0, 0, 0))
    draw.text((x, y), text, font=font, fill=fill, stroke_width=stroke_w, stroke_fill=(0, 0, 0))


async def synth_scene(voice_text: str, mp3_path: Path):
    """Synthesize speech + capture exact millisecond WordBoundary list."""
    comm = edge_tts.Communicate(voice_text, VOICE, rate=RATE, boundary="WordBoundary")
    words = []
    audio_bytes = bytearray()
    async for chunk in comm.stream():
        if chunk["type"] == "audio":
            audio_bytes.extend(chunk["data"])
        elif chunk["type"] == "WordBoundary":
            words.append(
                {
                    "text": chunk["text"],
                    "start": chunk["offset"] / 10_000_000.0,
                    "end": (chunk["offset"] + chunk["duration"]) / 10_000_000.0,
                }
            )
    mp3_path.write_bytes(audio_bytes)
    res = subprocess.run(
        [FFPROBE, "-v", "error", "-show_entries", "format=duration", "-of", "json", str(mp3_path)],
        capture_output=True,
        text=True,
        check=True,
    )
    dur = float(json.loads(res.stdout)["format"]["duration"])
    return dur, words


def group_words(words: list[dict], max_words: int = 3) -> list[list[dict]]:
    """Group word boundaries into punchy 2-3 word Shorts caption chunks."""
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        chars = sum(len(x["text"]) for x in cur) + len(cur) - 1
        if len(cur) >= max_words or chars >= 15 or w["text"].endswith((".", "?", "!")):
            chunks.append(cur)
            cur = []
    if cur:
        chunks.append(cur)
    return chunks


def render_overlay_elements(
    img: Image.Image,
    badge: str,
    badge_color: tuple[int, int, int],
    chunk: list[dict] | None,
    active_word_idx: int,
    progress: float,
) -> Image.Image:
    d = ImageDraw.Draw(img)

    # Top progress line
    d.rectangle([0, 0, W, 10], fill=(20, 28, 44))
    d.rectangle([0, 0, int(W * progress), 10], fill=GOLD)

    # Top punchy 2-3 word impact badge centered at y=250 (below YouTube top UI)
    f_badge = load_font(44)
    btxt = badge.upper()
    bb = d.textbbox((0, 0), btxt, font=f_badge)
    bw, bh = bb[2] - bb[0], bb[3] - bb[1]
    bx0 = (W - (bw + 64)) // 2
    d.rounded_rectangle([bx0, 242, bx0 + bw + 64, 242 + bh + 34], radius=22, fill=badge_color, outline=(0, 0, 0), width=4)
    d.text((bx0 + 32, 242 + (bh + 34 - bh) // 2 - bb[1]), btxt, font=f_badge, fill=(10, 14, 22))

    # HUGE centered 2-3 word word-synced kinetic caption at y=1180..1360 (100% centered, clear of bottom UI!)
    if chunk:
        f_cap = load_font(88)
        tokens = [w["text"].upper() for w in chunk]
        # Measure total width; split to 2 lines if wider than 900px
        lines = []
        cur_line = []
        for idx, tok in enumerate(tokens):
            test = " ".join(t for _, t in cur_line + [(idx, tok)])
            tw = d.textbbox((0, 0), test, font=f_cap)[2]
            if tw > 880 and cur_line:
                lines.append(cur_line)
                cur_line = [(idx, tok)]
            else:
                cur_line.append((idx, tok))
        if cur_line:
            lines.append(cur_line)

        cy = 1210 if len(lines) == 1 else 1165
        for line in lines:
            # Measure full line width with spaces
            widths = []
            space_w = d.textbbox((0, 0), " ", font=f_cap)[2]
            for idx, tok in line:
                tb = d.textbbox((0, 0), tok, font=f_cap)
                widths.append((idx, tok, tb[2] - tb[0]))
            total_w = sum(w for _, _, w in widths) + space_w * max(0, len(widths) - 1)
            lx = (W - total_w) // 2
            for idx, tok, tw in widths:
                is_active = idx == active_word_idx
                is_num = bool(re.search(r"[\$0-9%]", tok))
                color = GOLD if is_active else (CYAN if is_num else WHITE)
                draw_stroke_text(d, (lx, cy), tok, f_cap, color, stroke_w=9)
                lx += tw + space_w
            cy += 102

    return img


def build_pro_short(out_name: str, scenes: list[dict], preview_prefix: str):
    # First verify combined script with ig-human detect.py
    script_text = " ".join(sc["voice"] for sc in scenes)
    with tempfile.NamedTemporaryFile("w", suffix=".txt", encoding="utf-8", delete=False) as tf:
        tf.write(script_text)
        tpath = tf.name
    det = subprocess.run(["python", DETECT, tpath], capture_output=True, text=True)
    Path(tpath).unlink(missing_ok=True)
    print(f"\n=== {out_name} (ig-human detect.py) ===\n{det.stdout}")

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        meta = []
        wavs = []
        for idx, sc in enumerate(scenes):
            mp3 = tmp / f"s_{idx:02d}.mp3"
            dur, words = asyncio.run(synth_scene(sc["voice"], mp3))
            pad_dur = dur + 0.08
            wav = tmp / f"s_{idx:02d}.wav"
            subprocess.run(
                [FFMPEG, "-y", "-i", str(mp3), "-af", f"apad=whole_dur={pad_dur:.3f}", "-ar", "44100", "-ac", "2", str(wav)],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            wavs.append(wav)
            meta.append((sc, pad_dur, group_words(words, max_words=3)))

        concat_txt = tmp / "list.txt"
        concat_txt.write_text("\n".join(f"file '{w.as_posix()}'" for w in wavs), encoding="utf-8")
        voice_wav = tmp / "voice.wav"
        subprocess.run(
            [FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(voice_wav)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        total_dur = sum(m[1] for m in meta)
        out_mp4 = OUT / out_name
        cmd = [
            FFMPEG,
            "-y",
            "-f",
            "rawvideo",
            "-vcodec",
            "rawvideo",
            "-s",
            f"{W}x{H}",
            "-pix_fmt",
            "rgb24",
            "-r",
            str(FPS),
            "-i",
            "-",
            "-i",
            str(voice_wav),
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "20",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-shortest",
            "-movflags",
            "+faststart",
            str(out_mp4),
        ]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        elapsed = 0.0
        saved_previews = 0
        for s_idx, (sc, dur, chunks) in enumerate(meta):
            src = sc["image_fn"]()
            n_frames = max(1, int(round(dur * FPS)))
            mode = sc.get("mode", "fullbleed")
            pan_dir = 1.0 if s_idx % 2 == 0 else -1.0
            for f in range(n_frames):
                local_t = f / FPS
                frac = f / max(1, n_frames - 1)
                zoom = 1.04 + 0.10 * frac if mode == "fullbleed" else 1.0 + 0.06 * frac
                pan = pan_dir * (frac - 0.5) * 0.25
                prog = (elapsed + local_t) / total_dur

                # Find active 2-3 word caption chunk & active word synced to millisecond
                active_chunk = chunks[0] if chunks else None
                active_wi = 0
                for ch in chunks:
                    if local_t >= ch[0]["start"] - 0.04:
                        active_chunk = ch
                if active_chunk:
                    for wi, w in enumerate(active_chunk):
                        if local_t >= w["start"] - 0.03:
                            active_wi = wi

                frame = make_fullbleed_frame(src, zoom=zoom, pan_x=pan, mode=mode)
                frame = render_overlay_elements(frame, sc["badge"], sc["badge_color"], active_chunk, active_wi, prog)
                if f == n_frames // 2 and s_idx in (0, 2, 5):
                    saved_previews += 1
                    frame.save(OUT / f"{preview_prefix}_{saved_previews}.png", "PNG")
                proc.stdin.write(frame.tobytes())
            elapsed += dur

        proc.stdin.close()
        proc.wait()
        if proc.returncode != 0:
            raise RuntimeError(f"ffmpeg failed for {out_name}")
        print(f"Built {out_mp4.name}: {total_dur:.1f}s ({out_mp4.stat().st_size / (1024*1024):.2f} MB)")


def main():
    wt_m5 = ASSETS / "webtoons" / "webtoon_4panel_m5_ram_tax.png"
    wt_usb = ASSETS / "webtoons" / "webtoon_4panel_usbc_trap.png"

    # PRO SHORT 03: $399 Mini PC Trap (Full-bleed fast-cut + word-synced 96px captions!)
    build_pro_short(
        "short_03_pro_minipc_trap.mp4",
        [
            {
                "image_fn": lambda: Image.open(ASSETS / "comics" / "comic_m5_vs_minipc.jpg").convert("RGB"),
                "mode": "fullbleed",
                "badge": "$399 MINI PC TRAP",
                "badge_color": RED,
                "voice": "Nobody tells you why $399 Mini PCs actually cost more than $600 ones.",
            },
            {
                "image_fn": lambda: crop_webtoon_panel(wt_m5, 1),
                "mode": "fullbleed",
                "badge": "0GB RAM · 0GB SSD",
                "badge_color": RED,
                "voice": "Read the fine print. Those cheap Ryzen boxes are Barebone. Zero RAM. Zero SSD.",
            },
            {
                "image_fn": lambda: crop_webtoon_panel(wt_m5, 2),
                "mode": "fullbleed",
                "badge": "COSTS MORE!",
                "badge_color": GOLD,
                "voice": "Buy 32GB DDR5 and a 1TB drive yourself, and you'll pay more than a $599 complete box.",
            },
            {
                "image_fn": lambda: crop_webtoon_panel(wt_m5, 3),
                "mode": "fullbleed",
                "badge": "CHECK 3 SPECS",
                "badge_color": CYAN,
                "voice": "Also skip tiny single-fan units that scream on Zoom, and demand USB4 plus vapor-chamber cooling.",
            },
            {
                "image_fn": lambda: Image.open(ASSETS / "charts" / "chart_m5_vs_minipc.png").convert("RGB"),
                "mode": "ambient",
                "badge": "32GB FOR $599",
                "badge_color": GOLD,
                "voice": "Pick a real 32GB Mini PC from Beelink, GEEKOM, or Minisforum, and you'll crush a $1,600 laptop at your desk.",
            },
            {
                "image_fn": lambda: crop_webtoon_panel(wt_m5, 4),
                "mode": "fullbleed",
                "badge": "FREE TRAP CHECKER",
                "badge_color": GOLD,
                "voice": "Check our free 5-second Mini PC Trap Checker in the description before you buy.",
            },
        ],
        "pro_prev_minipc",
    )

    # PRO SHORT 04: 100W USB-C Hub Trap (Full-bleed fast-cut + word-synced 96px captions!)
    build_pro_short(
        "short_04_pro_usbc_trap.mp4",
        [
            {
                "image_fn": lambda: crop_webtoon_panel(wt_usb, 1),
                "mode": "fullbleed",
                "badge": "100W -> 85W?!",
                "badge_color": RED,
                "voice": "Nobody tells you a 100W USB-C hub only gives your laptop 85W.",
            },
            {
                "image_fn": lambda: crop_webtoon_panel(wt_usb, 2),
                "mode": "fullbleed",
                "badge": "4K 30HZ LAG",
                "badge_color": RED,
                "voice": "Even worse, cheap $20 hubs cap HDMI at 4K 30Hz. That's why your mouse feels laggy.",
            },
            {
                "image_fn": lambda: crop_webtoon_panel(wt_usb, 3),
                "mode": "fullbleed",
                "badge": "5GBPS SSD DROP",
                "badge_color": RED,
                "voice": "Plug an NVMe SSD into a 5Gbps dongle with a 4K screen, and it drops. Every time.",
            },
            {
                "image_fn": lambda: Image.open(ASSETS / "comics" / "comic_webtoon_desk.jpg").convert("RGB"),
                "mode": "fullbleed",
                "badge": "THE 15W TAX",
                "badge_color": GOLD,
                "voice": "Hubs steal 15 watts for themselves, and cheap cables cap at 60 watts even on a 140W brick.",
            },
            {
                "image_fn": lambda: crop_webtoon_panel(wt_usb, 4),
                "mode": "fullbleed",
                "badge": "BUY ONCE ($55)",
                "badge_color": CYAN,
                "voice": "Don't pay twice. Grab a 10Gbps 4K60 hub plus a 100W GaN charger and E-Marker cable.",
            },
            {
                "image_fn": lambda: Image.open(ASSETS / "comics" / "comic_4k_monitor.jpg").convert("RGB"),
                "mode": "fullbleed",
                "badge": "FREE WATTAGE TOOL",
                "badge_color": GOLD,
                "voice": "Run our free USB-C Wattage Selector in the description before upgrading your desk.",
            },
        ],
        "pro_prev_usbc",
    )


if __name__ == "__main__":
    main()
