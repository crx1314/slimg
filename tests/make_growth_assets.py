#!/usr/bin/env python3
"""Build README demo GIF + 1280x640 social preview cover.

Usage:
    pip install pillow        # only extra dependency for this script
    python tests/make_growth_assets.py

Outputs:
    assets/demo.gif
    assets/og-cover.png  (falls back to og-cover.jpg if PNG exceeds 1 MB)
"""
from __future__ import annotations

import base64
import os
import shutil
import tempfile
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
URL = (ROOT / "index.html").as_uri()
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)
BUNDLED = os.environ.get("PLAYWRIGHT_USE_BUNDLED") == "1"
FONT = '-apple-system, "Segoe UI", "PingFang SC", "Microsoft YaHei", "Noto Sans SC", sans-serif'
MONO = '"Cascadia Mono", "SFMono-Regular", Consolas, "Liberation Mono", monospace'


def launch(p):
    if BUNDLED:
        return p.chromium.launch(headless=True)
    for exe in ("/usr/local/bin/chromium", "/usr/bin/chromium", "/usr/bin/chromium-browser"):
        if Path(exe).exists():
            return p.chromium.launch(headless=True, executable_path=exe, args=["--no-sandbox", "--disable-dev-shm-usage"])
    return p.chromium.launch(headless=True)


def settle_done(page, target_kb=None):
    if target_kb is None:
        expr = """() => {
            const s = window.__slimg.getState();
            return s.items.length === 2 && s.items.every(i => i.state === 'done');
        }"""
    else:
        expr = """(kb) => {
            const s = window.__slimg.getState();
            return s.items.length === 2 && s.items.every(i => i.state === 'done' && i.targetKB === kb);
        }"""
    if target_kb is None:
        page.wait_for_function(expr, timeout=45000)
    else:
        page.wait_for_function(expr, arg=target_kb, timeout=60000)


def make_gif(browser, tmp: Path):
    ctx = browser.new_context(viewport={"width": 1440, "height": 980}, device_scale_factor=1, bypass_csp=True)
    page = ctx.new_page()
    page.goto(URL)
    page.wait_for_selector("#demoBtn")
    page.wait_for_timeout(500)

    frames: list[tuple[Path, int]] = []
    idx = 0

    def snap(ms: int):
        nonlocal idx
        idx += 1
        p = tmp / f"slimg-{idx:02d}.png"
        page.screenshot(path=str(p), full_page=False)
        frames.append((p, ms))

    # 1) empty rack -> click demo samples
    snap(420)
    page.click("#demoBtn")
    settle_done(page)
    page.wait_for_timeout(2600)  # let toast fade; readout shows 97% saved
    snap(900)

    # 2) film rack: before / after + ZIP button
    page.evaluate("() => window.scrollTo({top: 930, behavior: 'instant'})")
    page.wait_for_timeout(350)
    snap(780)

    # 3) target-size mode -> everything under 100 KB
    page.evaluate("() => window.scrollTo({top: 0, behavior: 'instant'})")
    page.wait_for_timeout(200)
    page.locator(".switch").click()
    page.click('[data-target="100"]')
    settle_done(page, target_kb=100)
    page.wait_for_timeout(500)
    page.evaluate("() => window.scrollTo({top: 930, behavior: 'instant'})")
    page.wait_for_timeout(300)
    snap(950)

    # 4) compare lightbox: drag divider across the sample photo
    page.evaluate("() => window.scrollTo({top: 0, behavior: 'instant'})")
    page.wait_for_timeout(150)
    page.locator(".film-row").first.locator('[data-act="compare"]').click()
    page.wait_for_timeout(550)
    snap(520)
    for val in (38, 62, 84):
        page.locator("#cmpRange").evaluate(
            "(el, v) => { el.value = String(v); el.dispatchEvent(new Event('input', { bubbles: true })); }",
            val,
        )
        page.wait_for_timeout(170)
        snap(230)
    page.wait_for_timeout(700)
    snap(650)
    ctx.close()

    # Assemble GIF with one shared palette to avoid flicker.
    imgs = [Image.open(p).convert("RGB").resize((960, 653), Image.Resampling.LANCZOS) for p, _ in frames]
    sheet = Image.new("RGB", (960 * 3, 653))
    for i, pos in enumerate((0, len(imgs) // 2, len(imgs) - 1)):
        sheet.paste(imgs[pos], (960 * i, 0))
    palette = sheet.quantize(colors=200, method=Image.Quantize.MEDIANCUT)
    qframes = [im.quantize(palette=palette, dither=Image.Dither.FLOYDSTEINBERG) for im in imgs]
    durations = [ms for _, ms in frames]
    out = OUT / "demo.gif"
    qframes[0].save(
        out,
        save_all=True,
        append_images=qframes[1:],
        duration=durations,
        loop=0,
        optimize=True,
        disposal=2,
    )
    print(f"wrote {out} ({out.stat().st_size} bytes, {len(qframes)} frames)")
    return frames


def make_cover(browser, out_png: Path):
    desktop = OUT / "screenshot-desktop.png"
    raw = Image.open(desktop).convert("RGB")
    w, h = raw.size
    crop = raw.crop((0, 0, w, min(h, int(w * 0.655))))
    tmp_png = out_png.parent / "_cover_shot.png"
    crop.save(tmp_png)
    shot_uri = "data:image/png;base64," + base64.b64encode(tmp_png.read_bytes()).decode("ascii")

    ctx = browser.new_context(viewport={"width": 1280, "height": 640}, device_scale_factor=1, bypass_csp=True)
    page = ctx.new_page()
    page.set_content(
        f"""<!doctype html><html><head><meta charset="utf-8"><style>
        *{{box-sizing:border-box}} html,body{{margin:0;width:1280px;height:640px;overflow:hidden}}
        body{{font-family:{FONT};color:#f2f4e6;background:
          radial-gradient(760px 460px at 88% 12%, rgba(216,255,62,.16), transparent 62%),
          radial-gradient(560px 460px at 4% 100%, rgba(123,255,168,.08), transparent 64%),
          linear-gradient(rgba(222,255,180,.035) 1px, transparent 1px) 0 0/44px 44px,
          linear-gradient(90deg, rgba(222,255,180,.035) 1px, transparent 1px) 0 0/44px 44px,
          #0b0d0b;position:relative}}
        body::before{{content:"";position:absolute;inset:0 0 auto 0;height:6px;background:#d8ff3e}}
        .left{{position:absolute;left:56px;top:50px;width:545px}}
        .brand{{display:flex;align-items:center;gap:12px;margin-bottom:34px}}
        .mark{{width:38px;height:38px;display:grid;place-items:center;background:#d8ff3e;color:#0b0d0b;font:900 24px/1 {MONO};border-radius:2px}}
        .brand b{{display:block;font-size:24px;letter-spacing:.06em;line-height:1.05}}
        .brand span{{display:block;font:11px/1.3 {MONO};color:#8e9a83;letter-spacing:.22em;margin-top:4px}}
        .kicker{{font:600 11.5px/1 {MONO};letter-spacing:.18em;color:#b9d547;margin-bottom:14px}}
        h1{{margin:0;font-family:"Arial Black","Segoe UI Black","Microsoft YaHei",sans-serif;font-size:66px;line-height:1.06;letter-spacing:-.02em;font-weight:900}}
        h1 .lime{{color:#d8ff3e}} h1 .hot{{color:#ff6238}}
        p.sub{{margin:20px 0 0;font-size:19px;line-height:1.65;color:#c9d0bc;letter-spacing:.02em}}
        p.sub b{{color:#f2f4e6}}
        .chips{{display:flex;gap:9px;margin-top:22px;flex-wrap:wrap}}
        .chip{{font:600 12px/1 {MONO};border:1px solid rgba(216,255,62,.42);background:rgba(216,255,62,.08);color:#e6f5b4;padding:8px 11px;letter-spacing:.04em}}
        .url{{display:flex;align-items:center;gap:12px;margin-top:30px}}
        .url .btn{{background:#d8ff3e;color:#0c1007;font:800 15px/1 {FONT};padding:11px 15px;letter-spacing:.02em}}
        .url span{{font:12px/1.5 {MONO};color:#8f9a85}}
        .shot{{position:absolute;right:28px;top:58px;width:660px;transform:rotate(-2.2deg);border:1px solid rgba(216,255,62,.34);box-shadow:18px 22px 0 rgba(216,255,62,.11), 0 32px 70px rgba(0,0,0,.66);overflow:hidden;background:#0b0d0b}}
        .shot img{{display:block;width:100%;height:auto}}
        .shot::after{{content:"";position:absolute;inset:0;box-shadow:inset 0 0 0 1px rgba(0,0,0,.35);pointer-events:none}}
        .tag{{position:absolute;right:46px;top:24px;background:#0c1007;border:1px solid #d8ff3e;color:#d8ff3e;font:700 11px/1 {MONO};letter-spacing:.12em;padding:7px 10px;transform:rotate(2deg);z-index:3}}
        </style></head><body>
        <div class="left">
          <div class="brand"><div class="mark">十</div><div><b>瘦图 SLIMG</b><span>LOCAL IMAGE PRESS / 本地批量压图台</span></div></div>
          <div class="kicker">SINGLE-FILE · 100% OFFLINE · NO UPLOAD</div>
          <h1>把图<span class="lime">压</span>小。<br>画质别<span class="hot">糊弄</span>。</h1>
          <p class="sub"><b>批量压缩 · 指定 KB · WebP / JPG / PNG</b><br>不上传、不登录、无水印，断网也能压。</p>
          <div class="chips"><span class="chip">80 张 / 批</span><span class="chip">压到目标 KB</span><span class="chip">ZIP 打包下载</span><span class="chip">MIT 开源</span></div>
          <div class="url"><span class="btn">crx1314.github.io/slimg</span><span>github.com/crx1314/slimg</span></div>
        </div>
        <div class="tag">★ MIT · FREE FOREVER</div>
        <div class="shot"><img src="{shot_uri}" alt="Slimg app"></div>
        </body></html>""",
        wait_until="load",
    )
    page.wait_for_timeout(180)
    page.screenshot(path=str(out_png))
    ctx.close()
    tmp_png.unlink(missing_ok=True)
    size = out_png.stat().st_size
    if size > 1_000_000:
        jpg = out_png.with_suffix(".jpg")
        Image.open(out_png).convert("RGB").save(jpg, quality=88, optimize=True, progressive=True)
        out_png.unlink(missing_ok=True)
        print(f"wrote {jpg} ({jpg.stat().st_size} bytes; PNG was {size} bytes)")
        return jpg
    print(f"wrote {out_png} ({size} bytes)")
    return out_png


def main():
    tmp = Path(tempfile.mkdtemp(prefix="slimg-assets-"))
    try:
        with sync_playwright() as p:
            browser = launch(p)
            make_gif(browser, tmp)
            make_cover(browser, OUT / "og-cover.png")
            browser.close()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()