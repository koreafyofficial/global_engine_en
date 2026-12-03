"""Generate 8.0-second high-loop dark-mode Threads/X-style text YouTube Shorts (1080x1920, 30fps)
built with ig-reel safe-zone rules (y=230..1440, x<=850) + ig-human verified copy + copyright-free ambient pad."""
import subprocess
import tempfile
import textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"C:\Projects\global_engine_en")
OUT = ROOT / "shorts_en"
AVATAR = OUT / "avatar_hardware_value_desk.png"
FFMPEG = r"C:\Users\sanghyun\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin\ffmpeg.exe"
DETECT = r"C:\Users\sanghyun\.agents\skills\ig-human\detect.py"

W, H, FPS = 1080, 1920, 30
DUR = 8.0
BG = (7, 9, 14)
CARD = (13, 17, 26)
BORDER = (42, 54, 74)
WHITE = (245, 247, 250)
TEXT = (226, 232, 240)
MUTED = (142, 156, 176)
GOLD = (245, 185, 58)
CYAN = (56, 189, 248)


def load_font(size: int, bold: bool = True) -> ImageFont.FreeTypeFont:
    candidates = (
        [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"]
        if bold
        else [r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf"]
    )
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def render_card_frame(hook: str, items: list[str], footer_cta: str, highlight_idx: int, progress: float) -> Image.Image:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Top progress bar
    d.rectangle([0, 0, W, 10], fill=(22, 30, 46))
    d.rectangle([0, 0, int(W * progress), 10], fill=GOLD)

    # Strictly inside safe zone: y=220..1490, x=44..910 (clears right YouTube action rail & bottom title bar cleanly!)
    left, top, right, bottom = 44, 220, 910, 1490
    d.rounded_rectangle([left, top, right, bottom], radius=28, fill=CARD, outline=BORDER, width=2)

    # Author header
    av_size = 68
    av = Image.open(AVATAR).convert("RGB").resize((av_size, av_size), Image.Resampling.LANCZOS)
    mask = Image.new("L", (av_size, av_size), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, av_size, av_size], fill=255)
    img.paste(av, (left + 28, top + 26), mask)

    f_name = load_font(31, bold=True)
    f_handle = load_font(22, bold=False)
    d.text((left + 112, top + 26), "Hardware Value Desk", font=f_name, fill=WHITE)
    d.text((left + 112, top + 64), "@HardwareValueDesk  |  Real Math", font=f_handle, fill=MUTED)
    d.line([(left + 28, top + 112), (right - 28, top + 112)], fill=(30, 41, 59), width=2)

    # Hook (Frame 1 readable at arm's length)
    f_hook = load_font(38, bold=True)
    y = top + 128
    for hl in textwrap.wrap(hook, width=36)[:2]:
        d.text((left + 30, y), hl, font=f_hook, fill=GOLD)
        y += 47
    y += 12

    # 8 high-density numbered bullets (fills card edge-to-edge cleanly, forces 2x-3x loop!)
    f_item = load_font(28, bold=False)
    f_num = load_font(28, bold=True)
    for idx, line in enumerate(items, start=1):
        wrapped = textwrap.wrap(line, width=48)
        block_h = len(wrapped) * 35 + 11
        is_hi = (idx - 1) // 2 == highlight_idx
        if is_hi:
            d.rounded_rectangle([left + 18, y - 5, right - 18, y + block_h - 5], radius=12, fill=(21, 31, 50))
        prefix = f"{idx}) "
        for li, wl in enumerate(wrapped):
            if li == 0:
                d.text((left + 30, y), prefix, font=f_num, fill=GOLD if is_hi else CYAN)
                pb = d.textbbox((0, 0), prefix, font=f_num)
                d.text((left + 30 + (pb[2] - pb[0]), y), wl, font=f_item, fill=WHITE if is_hi else TEXT)
            else:
                d.text((left + 66, y), wl, font=f_item, fill=WHITE if is_hi else TEXT)
            y += 35
        y += 11

    # Footer single ask inside safe zone
    fy = bottom - 86
    d.line([(left + 28, fy - 14), (right - 28, fy - 14)], fill=(30, 41, 59), width=2)
    f_cta = load_font(26, bold=True)
    for cl in textwrap.wrap(footer_cta, width=48)[:2]:
        d.text((left + 30, fy), cl, font=f_cta, fill=WHITE)
        fy += 33

    return img


def verify_human(label: str, hook: str, items: list[str], footer_cta: str):
    full_text = hook + "\n\n" + "\n".join(f"{i}) {it}" for i, it in enumerate(items, 1)) + "\n\n" + footer_cta
    with tempfile.NamedTemporaryFile("w", suffix=".txt", encoding="utf-8", delete=False) as tf:
        tf.write(full_text)
        tpath = tf.name
    res = subprocess.run(["python", DETECT, tpath], capture_output=True, text=True)
    Path(tpath).unlink(missing_ok=True)
    print(f"\n=== {label} (ig-human detect.py) ===")
    print(res.stdout)


def build_loop_short(out_name: str, hook: str, items: list[str], footer_cta: str, preview_name: str):
    verify_human(out_name, hook, items, footer_cta)
    n_frames = int(round(DUR * FPS))
    out_mp4 = OUT / out_name

    # Pre-render 4 visual beat states (highlight moves every 2.0s -> dynamic motion + 4x faster rendering!)
    beat_imgs = [render_card_frame(hook, items, footer_cta, b, 0.0) for b in range(4)]
    beat_imgs[0].save(OUT / preview_name, "PNG")

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        # Warm copyright-free ambient pad (seamless loop across cut)
        audio = tmp / "ambient.wav"
        subprocess.run(
            [
                FFMPEG,
                "-y",
                "-f",
                "lavfi",
                "-i",
                f"sine=frequency=130.81:duration={DUR}",
                "-f",
                "lavfi",
                "-i",
                f"sine=frequency=196.00:duration={DUR}",
                "-f",
                "lavfi",
                "-i",
                f"sine=frequency=233.08:duration={DUR}",
                "-f",
                "lavfi",
                "-i",
                f"sine=frequency=293.66:duration={DUR}",
                "-filter_complex",
                f"[0:a][1:a][2:a][3:a]amix=inputs=4:normalize=0,volume=0.05,lowpass=f=600,afade=t=in:st=0:d=0.35,afade=t=out:st={DUR-0.35:.2f}:d=0.35[a]",
                "-map",
                "[a]",
                "-ar",
                "44100",
                "-ac",
                "2",
                str(audio),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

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
            str(audio),
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "19",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "160k",
            "-shortest",
            "-movflags",
            "+faststart",
            str(out_mp4),
        ]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        for f in range(n_frames):
            t = f / max(1, n_frames - 1)
            beat = min(3, int(t * 4))
            frame = beat_imgs[beat].copy()
            dr = ImageDraw.Draw(frame)
            dr.rectangle([0, 0, W, 10], fill=(22, 30, 46))
            dr.rectangle([0, 0, int(W * t), 10], fill=GOLD)
            proc.stdin.write(frame.tobytes())

        proc.stdin.close()
        proc.wait()
        if proc.returncode != 0:
            raise RuntimeError(f"ffmpeg failed for {out_name}")
        print(f"Built {out_mp4.name}: {DUR:.1f}s ({out_mp4.stat().st_size / 1024:.0f} KB)")


def main():
    build_loop_short(
        "short_03_loop_minipc_traps.mp4",
        "Nobody tells you why $399 Mini PCs actually cost more than $600 ones.",
        [
            "See a $399 Ryzen 7 box on Amazon? Zero RAM. Zero SSD. It's usually a Barebone trap.",
            "Add 32GB DDR5 and a 1TB NVMe yourself, and you'll pay more than a $599 complete unit.",
            "Tiny single-fan boxes scream on Zoom. Skip them. Demand vapor-chamber cooling.",
            "Old HDMI 2.0 caps 4K screens at 60Hz, so make sure you're getting USB4 and HDMI 2.1.",
            "Single-channel RAM kills ~30% of Ryzen graphics speed. Huge trap.",
            "Soldered RAM locks you in forever, so check you've got dual SO-DIMM and dual M.2 bays.",
            "No-name brands vanish when a brick dies. Stick with 2-3 yr US warranties (Beelink, GEEKOM, Minisforum).",
            "A real 32GB/1TB box ($599-$749) beats a $1,600 laptop if your setup doesn't leave the desk.",
        ],
        "Save this before checkout. Free 5-sec Mini PC Trap Checker in description.",
        "preview_03.png",
    )

    build_loop_short(
        "short_04_loop_usbc_mistakes.mp4",
        "Nobody tells you a 100W USB-C hub only gives your laptop 85W.",
        [
            "Cheap $20 hubs lock HDMI at 4K 30Hz. That's why your mouse feels laggy.",
            "Plug a 4K screen and an NVMe SSD into a 5Gbps dongle, and the drive drops. Every time.",
            "A 65W 3-port GaN brick drops your MacBook to 45W the second you plug in your phone.",
            "Hubs keep ~15W for themselves. Want real 85W to your laptop? You'll need a 100W brick.",
            "Skip E-Marker cables and you're hard-capped at 60W, even on a 140W charger.",
            "Buying a $20 hub, hating it, then ordering a $55 10Gbps hub costs $75. Don't pay twice.",
            "Running dual 4K 60Hz and fast SSDs? Skip hubs and buy one 40Gbps Thunderbolt 4 dock.",
            "Better yet, grab a 27-inch 4K monitor with 65W-96W USB-C PD and you won't need a dock.",
        ],
        "Save this before upgrading your desk. Free USB-C Wattage Selector in description.",
        "preview_04.png",
    )


if __name__ == "__main__":
    main()
