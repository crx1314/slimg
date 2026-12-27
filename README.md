# Slimg · 瘦图

[![Tests](https://github.com/crx1314/slimg/actions/workflows/test.yml/badge.svg)](https://github.com/crx1314/slimg/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-d8ff3e.svg)](LICENSE)
[![Live demo](https://img.shields.io/badge/%E2%96%B6_Live_Demo-Try_in_Browser-d8ff3e)](https://crx1314.github.io/slimg/)
[![Single file](https://img.shields.io/badge/single--file-HTML-1b2118)]()
[![No upload](https://img.shields.io/badge/no_upload-100%25_local-1b2118)]()

**Shrink your images. Keep them sharp.**

[**▶ Try Slimg online →**](https://crx1314.github.io/slimg/) · [Download the standalone HTML](https://github.com/crx1314/slimg/releases/latest) · [中文说明](README.zh-CN.md)

<img src="assets/demo.gif" width="880" alt="Slimg demo: drop sample images, compress under 100 KB, drag the before/after slider">

> **中文简介**：瘦图 Slimg 是一个单文件、零依赖、100% 离线的批量图片压缩与格式转换工具。拖入 JPG / PNG / WebP / GIF / BMP / AVIF，选输出格式和画质，或直接设定“每张不超过 N KB”，在浏览器里当场压完：前后对比、单张下载、打包 ZIP，不上传、不登录、无水印、断网可用。完整中文说明见 [README.zh-CN.md](README.zh-CN.md)。

Slimg is a **single-file, zero-dependency, 100% offline** batch image compressor and converter. Drop JPG / PNG / WebP / GIF / BMP / AVIF files onto the page, pick an output format, adjust quality or cap the long edge — or simply say “no more than 200 KB each” — and it compresses everything right inside your browser. Compare before/after with a draggable slider, download files individually, or grab one ZIP.

No uploads, no sign-up, no queues, no daily quotas, no watermarks. It works with your network cable unplugged, and not a single image leaves your computer.

## Why not just use TinyPNG or iLoveIMG?

| | Slimg | Typical online image compressor (TinyPNG / iLoveIMG) |
| --- | --- | --- |
| Price | Free and MIT-licensed, no paid tier | Free tier with limits; paid plans for higher volume |
| Where your images go | Never leave browser memory | Uploaded to the vendor's servers |
| Batch & daily cap | Up to 80 images per batch, no daily quota | Free-tier batch or daily limits |
| Target file size | Built in — set “under N KB” and it searches quality + dimensions | Usually manual, or not available |
| ZIP of all results | Built in | Often limited or paywalled |
| Offline | Works offline as one HTML file | Needs a network connection |

*Third-party names are trademarks of their owners; competitor features and pricing can change. If you need EXIF/ICC preservation, HEIC decoding, or cloud pipelines, use a dedicated professional tool — Slimg deliberately stays small and local.*

## Who is it for

**It is for you if:**

- You regularly resize product shots, blog or social media images, slide assets, or storefront banners and don't want a monthly subscription for batch compression;
- You're tired of free-tier quotas, upload queues, file-count limits, or waiting rooms on online tools like TinyPNG and iLoveIMG;
- You need to get under a hard size cap — “under 200 KB / 500 KB” — for a job portal, journal submission, or school assignment;
- Your images contain faces, IDs, contracts, medical records, or client material and simply cannot go to a third-party server;
- You work offline, on an intranet, or want to hand a single HTML file to a colleague and have it just work;
- You want to hit a target KB instead of guessing quality values by trial and error.

**It is not for you if:**

- You need to preserve EXIF / GPS / ICC color profiles, prepress color management, or squeeze lossless PNGs to the last byte;
- You need native HEIC / HEIF decoding, SVG vector handling, PSD / TIFF / RAW, or camera raw files;
- You need animated GIFs preserved frame by frame, or batch video / PDF compression;
- You need a server-backed pipeline with hundreds of huge images, resumable queues, or cloud transcoding;
- You're looking for AI retouching, upscaling, background removal, or collage layout — Slimg does one job: compression and format conversion.

## What it solves

- **Online tools want your uploads.** Many services send your images to a server just to queue them. Slimg does everything in browser memory.
- **Free tiers run out.** A few images a day, a few per batch, then pay up. Slimg handles up to 80 images per batch with no daily limit and no fee.
- **Hitting a file-size cap is guesswork.** Instead of dragging the quality slider and re-downloading, turn on target size: Slimg binary-searches quality, then scales down step by step until the file fits. If it can't get there, it tells you instead of pretending.
- **Downloading one by one is tedious.** Pack all results into a single ZIP, with `-slim` suffixes and automatic collision handling.
- **You can't tell how much quality you lost.** Each image shows before/after sizes, saved percentage, and a draggable comparison lightbox.

## Features

| Area | What it does |
| --- | --- |
| Input | Click to pick, drag anywhere onto the page, or paste a screenshot with `Ctrl` / `⌘` + `V`; up to 80 images per batch; accepts JPG / PNG / WebP / GIF / BMP / AVIF. HEIC / HEIF, SVG, non-images, empty files, duplicates, and overflow files are skipped and listed with reasons |
| Demo images | Two built-in Chinese sample images generated on the fly with Canvas, so you can try it empty-handed |
| Output formats | Smart (WebP), WebP, JPG, PNG. WebP and PNG keep transparency; JPG fills transparent areas with white |
| Quality | Q20–100 slider, default 82. 80–85 suits photos; UI screenshots with small text can go 90+ |
| Long edge | Original / 2560 / 1920 / 1280 / 800, downscale only, aspect ratio preserved |
| Target size | “No more than N KB each” (20–20480 KB, presets 100 / 200 / 500): binary search on quality, then proportional downscaling; PNG switches to Smart WebP; if it still can't fit, it is labelled “未达目标” (target not met) with the real resulting size |
| Auto re-compress | Changing format, quality, long edge, or target size silently re-runs the whole batch — there is no “Start” button to hunt for |
| Readout | Live totals: finished count, original size, output size, average reduction, total saved |
| Compare lightbox | Before/after view for every image with a draggable divider, plus size and output settings |
| Download | Single file download (`name-slim.webp/jpg/png`, automatic `-slim-2` on collisions); one-click ZIP written in pure JavaScript with UTF-8 Chinese filenames and CRC32 checks |
| Privacy | Strict CSP blocks all network access; no localStorage / IndexedDB writes, so a refresh clears everything |
| Responsive | Wide desktop layout, single-column mobile layout with touch-friendly comparison slider |

## Screenshots

Before/after lightbox: drag the slider to inspect details and see the size delta.

![Before/after comparison lightbox](assets/screenshot-compare.png)

Target-size mode: both sample images fit under 100 KB, with the actual output parameters shown on the film rack.

![Target size 100 KB](assets/screenshot-target.png)

Mobile layout: single column, no horizontal overflow, touch-friendly comparison.

<img src="assets/screenshot-mobile.png" width="300" alt="Slimg mobile layout">

## Quick start

### Use it directly

1. Get this repository (download the ZIP or `git clone`).
2. Double-click `index.html`. No install, build step, network connection, or server required.
3. Got no images handy? Click “没图？拿两张样片试试” to try the two built-in sample images.

Any static server works too:

```bash
python3 -m http.server 8080
# open http://localhost:8080
```

`index.html` is completely self-contained: you can send that single file to someone else and it still works.

### Use it online

Open <https://crx1314.github.io/slimg/> — nothing to install, and no file is uploaded. After the page loads it makes no network requests, so it keeps working even if you go offline.

### Download the standalone HTML

Grab `Slimg-v1.0.0.html` from [Releases](https://github.com/crx1314/slimg/releases/latest), double-click it, and start compressing. One file, no install.

### Clone locally

```bash
git clone https://github.com/crx1314/slimg.git
cd slimg
# double-click index.html
```

## How to use it

### 1. Add images

- Drag one or more images anywhere onto the page, click “选择图片 / 添加图片”, or paste a screenshot with `Ctrl` (`⌘` on macOS) + `V`.
- Up to 80 images per batch. Files beyond the cap, HEIC / HEIF, SVG, non-images, zero-byte files, and duplicates already on the rack are skipped — each with a plain-language reason below the drop zone.
- Images live in page memory only. Refreshing or closing the tab clears the list.

### 2. Tune the press settings

- **Output format:** “智能” (Smart) means WebP — usually the smallest and still transparent-aware. Pick `JPG` for maximum compatibility (white background fills transparency); pick `PNG` for lossless icons and line art.
- **Quality:** Q20–100, default 82. Photos usually look fine at 80–85; small-text screenshots can go 90+.
- **Long edge:** Downscale only. Choosing 1920 turns 4000×3000 into 1920×1440; images already smaller stay untouched.
- **Target size:** Flip the switch and enter a per-image cap in KB (20–20480, or use the 100 / 200 / 500 presets). Slimg first tries high quality, binary-searches quality down if needed, then scales dimensions down and searches again, up to nine rounds. If it still can't fit, it never fakes success: the row is marked “未达目标” and keeps the smallest result it could produce.

Every settings change automatically re-compresses the batch — no separate “Start” button.

### 3. Compare and download

- Each result row shows the output format, actual quality (auto-solved Q in target mode), long edge, and before/after sizes. Click “对比” to open the lightbox and drag the divider.
- “下载” saves a single image as `name-slim.webp`; collisions become `-slim-2`, `-slim-3`, and so on.
- “打包下载 ZIP” packs every successful output into one ZIP. The archive is store-only (images are already compressed), uses UTF-8 filename flags, and opens cleanly in Windows Explorer, macOS Archive Utility, and 7-Zip.
- “移除” drops one image; “全部清空” empties the rack. Re-adding the same file later processes it again.

### 4. Tips

- Outputs always get a new `-slim` name and never overwrite your originals.
- For “smallest but still readable”: Smart (WebP) + Q80-ish. If a platform only accepts JPG, switch to JPG.
- For hard caps: turn on target size and enter the exact KB limit. If a result says it missed the target, double-check that the target is realistic (compressing a 4000px photo to 20 KB usually isn't).
- For transparent logos, icons, or ID photos: choose PNG or WebP, not JPG.

## Supported formats and known limitations

| Item | Details |
| --- | --- |
| Input formats | JPG / JPEG / PNG / WebP / GIF / BMP / AVIF (AVIF decoding depends on the browser) |
| Output formats | WebP (Smart / WebP), JPG, PNG |
| Batch limit | 80 images at a time; no daily quota. Clear the rack and continue with the next batch |
| Not supported | HEIC / HEIF, SVG, TIFF, PSD, RAW, ICO, PDF — skipped with a reason |
| Animated GIF | Only the first frame is decoded; output is a static image |
| Metadata | Re-encoding through a Canvas bitmap drops original EXIF, GPS, and ICC metadata; phone photo orientation is applied correctly |
| PNG | Lossless encoding can produce a larger file than the original; target-size mode switches PNG to Smart WebP automatically |
| Target size | Very small targets (e.g. dozens of KB for a big photo) may be unreachable and are marked “未达目标”; PNG cannot be squeezed to a target size directly |
| Browsers | Recent Chrome / Edge / Firefox / Safari with Canvas `toBlob` and WebP encoding. If WebP encoding is unavailable, the app says so and suggests JPG |
| Large files / many images | Processing happens in browser memory; very large images or 80 high-resolution photos are bounded by device RAM and CPU |
| ZIP | Store-only (no extra compression), individual files under 4 GB. Images are already compressed, so this is a feature, not a bug |
| Persistence | Nothing is saved to local storage; refresh clears the rack, so download before closing |

## FAQ

**Does it really never upload my images?**

Correct. The page sets `default-src 'none'` and `connect-src 'none'` in its CSP, so scripts cannot make a single network request. Double-click `index.html` with the network unplugged and it still works; decoding, resizing, encoding, and ZIP writing all happen in browser memory. The repository's end-to-end test also verifies that `fetch` is blocked by CSP and that no external requests are made.

**Is it free? Watermarks, quotas, ads?**

Free, no watermark, no ads, no analytics, no account, and no daily quota. It is an MIT-licensed open-source project.

**Why doesn't PNG shrink — or get bigger?**

PNG is lossless; re-encoding a PNG through Canvas doesn't guarantee a smaller file. Icons, line art, and flat screenshots are the right fit for PNG. Choose Smart (WebP) or JPG when you need real savings.

**Why does target size say “未达目标”?**

The requested cap may be below what the browser's encoder can reach (Slimg won't shrink below 32px just to cheat). Raise the target, switch to WebP / JPG, or start from a smaller image.

**Why doesn't HEIC work?**

Most desktop browsers cannot decode HEIC into a bitmap. Export the photo as JPG or PNG from your phone or system gallery first.

**Why did my GIF stop moving?**

Canvas only decodes the first frame, so the output is static. Use a dedicated animated-GIF tool if you need the animation.

**Does it strip EXIF / GPS?**

Yes. Re-drawing onto Canvas and re-encoding leaves out original EXIF, GPS, and ICC data. That's usually good for privacy — keep the original if you need that metadata.

**Why the `-slim` filename suffix?**

So originals are never overwritten and outputs are easy to tell apart. Name collisions become `-slim-2`, `-slim-3`, etc.

**How many images at once? Does it work on phones?**

Up to 80 in the current rack, with no total limit. Phones work in a single-column layout with a touch-friendly compare slider, though large batches are bounded by phone memory and browser encoding support.

**Can I use it commercially?**

Yes. The code is MIT-licensed: use, modify, distribute, and sell freely, keeping the copyright and license notice in `LICENSE`.

## Privacy and security

- No backend, accounts, analytics, remote fonts, CDN assets, or ads;
- Strict CSP: `default-src 'none'`, `connect-src 'none'`, `media-src 'none'`, `form-action 'none'`;
- Images stay in browser memory — no localStorage, IndexedDB, or Service Worker writes; refresh clears them;
- Re-encoded outputs carry no EXIF / GPS / ICC metadata from the source;
- The page does not auto-update or execute remote code.

See [SECURITY.md](SECURITY.md) for how to report security issues.

## Development and testing

```bash
# 1. Core unit tests (zero dependencies, Node 18+)
node --test tests/core.test.mjs        # or npm test

# 2. Browser end-to-end tests (optional; needs Playwright + Chromium)
pip install playwright
python -m playwright install chromium
python tests/e2e.py                   # or npm run test:e2e

# 3. Regenerate README screenshots, demo GIF and social preview (needs Pillow)
pip install pillow
python tests/make_growth_assets.py
```

On Linux / CI set `PLAYWRIGHT_USE_BUNDLED=1` to launch Playwright's bundled Chromium directly; `.github/workflows/test.yml` already does this for GitHub Actions.

### Project layout

```text
slimg/
├── index.html              # single-file app (CSS + core engine + UI inline)
├── assets/                 # README screenshots, demo.gif & social cover
│   ├── demo.gif
│   ├── og-cover.png
│   ├── screenshot-desktop.png
│   ├── screenshot-compare.png
│   ├── screenshot-target.png
│   └── screenshot-mobile.png
├── tests/
│   ├── core.test.mjs       # pure-function unit tests
│   ├── e2e.py              # Chromium end-to-end regression
│   ├── screenshots.py      # regenerate README screenshots
│   └── make_growth_assets.py  # regenerate demo.gif + og-cover.png
├── robots.txt / sitemap.xml
├── .github/                # Actions workflow, issue / PR templates
├── CONTRIBUTING.md
├── CHANGELOG.md
├── SECURITY.md
├── LICENSE
└── README.zh-CN.md
```

### Browser support

Modern browsers with Canvas `toBlob`, `createImageBitmap` (with `<img>` fallback), Blob downloads, and ES2017+: Chrome / Edge 90+, Firefox 90+, Safari 15+. WebP output requires browser WebP encoding; otherwise the app reports an error and suggests JPG. AVIF decoding varies by browser version.

## Contributing

Issues and pull requests are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).

## Roadmap

Ideas, not commitments:

- Optional filename templates and custom suffix;
- Smarter lossless PNG optimization (e.g. palette quantization);
- Folder drag-and-drop with directory structure preserved;
- Remembering the last press settings locally (without storing images).

## Disclaimer

This tool is provided “AS IS”, without warranty of any kind, express or implied, including but not limited to merchantability, fitness for a particular purpose, and non-infringement.

- Compression and transcoding results depend on the browser's built-in encoder, device performance, and the source image. Quality may drop, target sizes may be missed, and colors or alpha may change. **Keep your originals and inspect every downloaded output** before relying on it.
- Re-encoding strips EXIF / GPS / ICC metadata. Use professional tools and consult a qualified professional for archiving, print production, forensics, or compliance work that depends on that metadata.
- The authors and contributors are not liable for any direct, indirect, incidental, or consequential damages (including data loss, image-quality loss, business loss, or third-party claims) arising from the use of or inability to use this tool.
- You are responsible for holding the legal rights to the images you process and for confirming that your outputs meet the size, format, and quality requirements of your target platform. Do not use this tool for unlawful or infringing content.

## Star Slimg

If Slimg saved you an upload, a quota, or a subscription, **give it a star** so more people can find it — and send the [live link](https://crx1314.github.io/slimg/) to someone still wrestling with an online compressor.

[![GitHub stars](https://img.shields.io/github/stars/crx1314/slimg?style=social)](https://github.com/crx1314/slimg)

## License

[MIT](LICENSE) © 2026 Slimg contributors