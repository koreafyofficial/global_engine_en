"""Generate broadcast-quality 1080x1920 30fps English YouTube Shorts MP4s using edge-tts + PIL + ffmpeg."""
import asyncio
import json
import subprocess
import tempfile
import textwrap
from pathlib import Path
import edge_tts
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"C:\Projects\global_engine_en")
ASSETS = ROOT / "docs" / "assets"
OUT = ROOT / "shorts_en"
OUT.mkdir(parents=True, exist_ok=True)

FFMPEG = r"C:\Users\sanghyun\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin\ffmpeg.exe"
FFPROBE = r"C:\Users\sanghyun\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin\ffprobe.exe"

W, H, FPS = 1080, 1920, 30
NAVY = (12, 19, 34)
SLATE = (24, 35, 56)
GOLD = (245, 185, 58)
WHITE = (250, 252, 255)
MUTED = (160, 174, 192)
VOICE = "en-US-AndrewNeural"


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


async def synth_segment(text: str, mp3_path: Path, rate: str = "+8%") -> float:
    comm = edge_tts.Communicate(text, VOICE, rate=rate)
    await comm.save(str(mp3_path))
    res = subprocess.run(
        [FFPROBE, "-v", "error", "-show_entries", "format=duration", "-of", "json", str(mp3_path)],
        capture_output=True,
        text=True,
        check=True,
    )
    return float(json.loads(res.stdout)["format"]["duration"])


def fit_visual(img: Image.Image, target_w: int, target_h: int, mode: str = "cover", zoom: float = 1.0) -> Image.Image:
    if mode == "cover":
        src_r = img.width / img.height
        dst_r = target_w / target_h
        if src_r > dst_r:
            nw = int(img.height * dst_r)
            l = (img.width - nw) // 2
            img = img.crop((l, 0, l + nw, img.height))
        else:
            nh = int(img.width / dst_r)
            t = (img.height - nh) // 2
            img = img.crop((0, t, img.width, t + nh))
        if zoom > 1.001:
            cw, ch = int(img.width / zoom), int(img.height / zoom)
            l = (img.width - cw) // 2
            t = (img.height - ch) // 2
            img = img.crop((l, t, l + cw, t + ch))
        return img.resize((target_w, target_h), Image.Resampling.LANCZOS)
    else:
        scale = min(target_w / img.width, target_h / img.height) * zoom
        nw, nh = int(img.width * scale), int(img.height * scale)
        resized = img.resize((nw, nh), Image.Resampling.LANCZOS)
        canvas = Image.new("RGB", (target_w, target_h), (11, 18, 32))
        x = (target_w - nw) // 2
        y = (target_h - nh) // 2
        canvas.paste(resized, (x, y))
        return canvas


def draw_frame(
    badge: str,
    top_title: str,
    visual_img: Image.Image,
    visual_mode: str,
    caption: str,
    stat_pill: str,
    progress: float,
    zoom: float,
) -> Image.Image:
    canvas = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(canvas)

    # Top progress bar
    draw.rectangle([0, 0, W, 12], fill=SLATE)
    draw.rectangle([0, 0, int(W * max(0.0, min(1.0, progress))), 12], fill=GOLD)

    # Top category badge (safe below YouTube top icons: y=95)
    f_badge = load_font(28, bold=True)
    btxt = badge.upper()
    bb = draw.textbbox((0, 0), btxt, font=f_badge)
    bw, bh = bb[2] - bb[0], bb[3] - bb[1]
    bx0 = (W - (bw + 48)) // 2
    draw.rounded_rectangle([bx0, 92, bx0 + bw + 48, 92 + bh + 22], radius=24, fill=GOLD)
    draw.text((bx0 + 24, 100), btxt, font=f_badge, fill=NAVY)

    # Top hook title (y=170..300)
    f_title = load_font(52, bold=True)
    tlines = textwrap.wrap(top_title, width=25)[:2]
    ty = 172
    for line in tlines:
        tb = draw.textbbox((0, 0), line, font=f_title)
        draw.text(((W - (tb[2] - tb[0])) // 2, ty), line, font=f_title, fill=WHITE)
        ty += 64

    # Centerpiece visual stage (y=328..1198 -> 980x870)
    pad = 50
    stage_w, stage_h = W - pad * 2, 860
    stage_top = 330
    vis = fit_visual(visual_img, stage_w, stage_h, mode=visual_mode, zoom=zoom)
    draw.rounded_rectangle(
        [pad - 4, stage_top - 4, pad + stage_w + 4, stage_top + stage_h + 4],
        radius=24,
        fill=SLATE,
        outline=GOLD,
        width=4,
    )
    canvas.paste(vis, (pad, stage_top))

    # Stat callout pill (y=1220..1292)
    f_stat = load_font(34, bold=True)
    sb = draw.textbbox((0, 0), stat_pill, font=f_stat)
    sw, sh = sb[2] - sb[0], sb[3] - sb[1]
    sx0 = (W - (sw + 54)) // 2
    draw.rounded_rectangle([sx0, 1222, sx0 + sw + 54, 1222 + sh + 26], radius=20, fill=SLATE, outline=GOLD, width=2)
    draw.text((sx0 + 27, 1232), stat_pill, font=f_stat, fill=GOLD)

    # Kinetic caption box in YouTube Shorts safe zone (y=1325..1565, strictly above bottom UI y>1620, left of right buttons)
    cap_left, cap_right = 56, W - 130
    cap_w = cap_right - cap_left
    draw.rounded_rectangle([cap_left, 1326, cap_right, 1570], radius=24, fill=(8, 13, 24), outline=(51, 65, 85), width=2)
    f_cap = load_font(44, bold=True)
    clines = textwrap.wrap(caption, width=28)[:4]
    total_ch = len(clines) * 56
    cy = 1326 + (244 - total_ch) // 2
    for line in clines:
        cb = draw.textbbox((0, 0), line, font=f_cap)
        lx = cap_left + (cap_w - (cb[2] - cb[0])) // 2
        draw.text((lx + 2, cy + 2), line, font=f_cap, fill=(0, 0, 0))
        draw.text((lx, cy), line, font=f_cap, fill=WHITE)
        cy += 56

    # Subtle brand watermark inside safe top-bottom zone (y=1590)
    f_wm = load_font(24, bold=False)
    wm = "Quant Value Desk  |  Free Calculator in Pinned Comment"
    wb = draw.textbbox((0, 0), wm, font=f_wm)
    draw.text(((cap_left + cap_right - (wb[2] - wb[0])) // 2, 1586), wm, font=f_wm, fill=MUTED)

    return canvas


def build_short(out_name: str, badge: str, top_title: str, scenes: list[dict]):
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        durations = []
        audio_files = []
        for idx, sc in enumerate(scenes):
            mp3 = tmp / f"seg_{idx:02d}.mp3"
            dur = asyncio.run(synth_segment(sc["voice"], mp3))
            durations.append(dur + 0.18)
            audio_files.append(mp3)

        # Concatenate audio with slight 0.18s pause between scenes
        concat_list = tmp / "audio_list.txt"
        padded_wavs = []
        for idx, (mp3, dur) in enumerate(zip(audio_files, durations)):
            wav = tmp / f"seg_{idx:02d}.wav"
            subprocess.run(
                [FFMPEG, "-y", "-i", str(mp3), "-af", f"apad=whole_dur={dur:.3f}", "-ar", "44100", "-ac", "2", str(wav)],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            padded_wavs.append(wav)
        concat_list.write_text("\n".join(f"file '{w.as_posix()}'" for w in padded_wavs), encoding="utf-8")
        full_audio = tmp / "full_audio.wav"
        subprocess.run(
            [FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list), "-c", "copy", str(full_audio)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        # Render video frames directly into ffmpeg stdin pipe
        total_dur = sum(durations)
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
            str(full_audio),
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
        for sc, dur in zip(scenes, durations):
            img = Image.open(sc["image"]).convert("RGB")
            n_frames = max(1, int(round(dur * FPS)))
            mode = sc.get("mode", "cover")
            for f in range(n_frames):
                local_t = f / max(1, n_frames - 1)
                zoom = 1.0 + 0.06 * local_t if mode == "cover" else 1.0 + 0.02 * local_t
                prog = (elapsed + f / FPS) / total_dur
                frame = draw_frame(badge, top_title, img, mode, sc["caption"], sc["stat"], prog, zoom)
                proc.stdin.write(frame.tobytes())
            elapsed += dur

        proc.stdin.close()
        proc.wait()
        if proc.returncode != 0:
            raise RuntimeError(f"ffmpeg failed for {out_name}")
        size_mb = out_mp4.stat().st_size / (1024 * 1024)
        print(f"Built {out_mp4.name}: {total_dur:.1f}s ({size_mb:.2f} MB)")


def main():
    # SHORT 01: EcoFlow DELTA 2 Real Blackout Runtime Math
    build_short(
        "short_01_ecoflow_blackout_math.mp4",
        "Home Backup Power Math",
        "Why 1,024Wh Batteries Die 2 Hours Early",
        [
            {
                "image": ASSETS / "comics" / "comic_ecoflow_blackout.jpg",
                "mode": "cover",
                "stat": "Spec Sheet: 8.5 hrs  vs  Real: ~6.2-7.0 hrs",
                "caption": "Think a 1,024Wh power station runs your desk for 8.5 hours? Here is why it dies 2 hours early.",
                "voice": "Think a one-thousand-twenty-four watt-hour power station runs your home office for eight and a half hours? Here is why it dies two hours early.",
            },
            {
                "image": ASSETS / "webtoons" / "webtoon_4panel_ecoflow_inverter.png",
                "mode": "contain",
                "stat": "Hidden Loss #1: ~18% 120V AC Inverter Heat",
                "caption": "Most buyers just divide 1,024 by 120 watts. They forget two hidden 120V AC losses.",
                "voice": "Most buyers simply divide one-thousand-twenty-four by one hundred twenty watts. They forget two hidden AC inverter losses.",
            },
            {
                "image": ASSETS / "charts" / "chart_ecoflow_real_runtime.png",
                "mode": "contain",
                "stat": "Real Usable AC Capacity: ~840Wh (Not 1,024Wh)",
                "caption": "120V inverter conversion wastes ~18% as heat, plus 15-25W every hour just sitting at idle.",
                "voice": "First, the 120-volt inverter wastes about eighteen percent as heat. Second, leaving the AC switch on burns fifteen to twenty-five watts every hour, even at idle.",
            },
            {
                "image": ASSETS / "comics" / "comic_ecoflow_blackout.jpg",
                "mode": "cover",
                "stat": "Pro Fix: Turn AC OFF -> Use 100W USB-C Direct",
                "caption": "Turn the AC outlet OFF and charge laptops via 100W USB-C PD direct to win those hours back.",
                "voice": "So your real usable capacity drops to roughly eight hundred forty watt-hours. Turn off the AC switch and plug laptops straight into 100-watt USB-C to get those hours back.",
            },
            {
                "image": ASSETS / "pins" / "pin_01_ecoflow_runtime.png",
                "mode": "contain",
                "stat": "Free 120V Runtime Calculator in Pinned Comment",
                "caption": "Test your exact router, monitor, or fridge load free — link in the pinned comment.",
                "voice": "Test your exact router, monitor, or fridge load with our free browser runtime calculator. Link in the pinned comment.",
            },
        ],
    )

    # SHORT 02: 27" 4K vs QHD 144Hz macOS Blurry Font Trap
    build_short(
        "short_02_4k_vs_qhd_macos_blur.mp4",
        "MacBook Monitor Guide",
        "Why 27\" 1440p Looks Blurry on MacBook",
        [
            {
                "image": ASSETS / "comics" / "comic_4k_monitor.jpg",
                "mode": "cover",
                "stat": "27\" 1440p (109 PPI)  vs  27\" 4K (163 PPI)",
                "caption": "Why does a 27-inch 1440p monitor look blurry on a MacBook, yet sharp on Windows?",
                "voice": "Why does a brand-new 27-inch 1440p monitor look blurry on a MacBook, yet razor sharp on Windows?",
            },
            {
                "image": ASSETS / "webtoons" / "webtoon_4panel_4k_macos.png",
                "mode": "contain",
                "stat": "macOS Removed Subpixel Font Smoothing",
                "caption": "It is not your eyes — 27-inch QHD is only 109 PPI, and macOS dropped subpixel smoothing.",
                "voice": "It is not your eyes, it is pixel density. Twenty-seven-inch 1440p is only one hundred nine pixels per inch, and Apple removed subpixel font smoothing years ago.",
            },
            {
                "image": ASSETS / "charts" / "chart_4k_vs_qhd_ppi.png",
                "mode": "contain",
                "stat": "+50% Linear Pixel Density -> Retina Sharp Text",
                "caption": "Windows ClearType handles 109 PPI easily, but macOS needs 4K (163 PPI) for crisp HiDPI code.",
                "voice": "Windows ClearType handles 109 PPI smoothly, which makes 1440p 144-hertz a great Windows gaming deal. On macOS, jumping to 27-inch 4K hits 163 PPI and snaps code razor sharp.",
            },
            {
                "image": ASSETS / "pins" / "pin_12_lg_vs_dell_4k_monitors.png",
                "mode": "contain",
                "stat": "Sub-$400 4K Picks + Free Calculator Below",
                "caption": "One 65W-96W USB-C cable charges your Mac too. Top sub-$400 4K picks in the pinned comment.",
                "voice": "Plus one 65 to 96 watt USB-C cable charges your MacBook at the same time. See our top sub-400 dollar 4K USB-C monitors and free calculator in the pinned comment.",
            },
        ],
    )


if __name__ == "__main__":
    main()
