#!/usr/bin/env python3
"""Browser regression tests for Slimg. Run: python tests/e2e.py"""
from __future__ import annotations

import io
import json
import os
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parent.parent
URL = (ROOT / "index.html").as_uri()
BUNDLED = os.environ.get("PLAYWRIGHT_USE_BUNDLED") == "1"


def launch(p):
    if BUNDLED:
        return p.chromium.launch(headless=True)
    for exe in ("/usr/local/bin/chromium", "/usr/bin/chromium", "/usr/bin/chromium-browser"):
        if Path(exe).exists():
            return p.chromium.launch(headless=True, executable_path=exe, args=["--no-sandbox", "--disable-dev-shm-usage"])
    return p.chromium.launch(headless=True)


def state(page):
    return page.evaluate("window.__slimg.getState()")


def wait_done(page, count=None, timeout=45000):
    page.wait_for_function(
        """(n) => {
            const s = window.__slimg.getState();
            return s.items.length > 0 && (n === null || s.items.length === n) &&
              s.items.every(i => i.state === 'done' || i.state === 'error');
        }""",
        arg=count,
        timeout=timeout,
    )


def csp_blocks_network(browser):
    """Load without CSP bypass and confirm in-page fetch is blocked."""
    ctx = browser.new_context()
    page = ctx.new_page()
    external = []
    page.on("request", lambda r: external.append(r.url) if r.url.startswith(("http://", "https://")) else None)
    page.goto(URL)
    page.wait_for_selector("#heroPick")
    result = page.evaluate("""async () => {
        try { await fetch('https://example.com/upload', { method: 'POST', body: 'x' }); return 'sent'; }
        catch (e) { return 'blocked:' + (e && e.name); }
    }""")
    assert result.startswith("blocked:"), f"CSP failed to block fetch: {result}"
    assert external == [], f"Unexpected network requests: {external}"
    # Confirm the core script still ran under the strict CSP.
    assert page.evaluate("typeof window.SlimgCore === 'object' && window.SlimgCore.version === '1.0.0'")
    assert page.title().startswith("瘦图 Slimg")
    ctx.close()


def main():
    tmp = Path(tempfile.mkdtemp(prefix="slimg-e2e-"))
    try:
        with sync_playwright() as p:
            browser = launch(p)
            csp_blocks_network(browser)

            ctx = browser.new_context(viewport={"width": 1440, "height": 1000}, accept_downloads=True, bypass_csp=True)
            page = ctx.new_page()
            errors, console_errors, requests = [], [], []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("console", lambda m: console_errors.append(m.text) if m.type == "error" else None)
            page.on("request", lambda r: requests.append(r.url))
            page.goto(URL)
            page.wait_for_selector("#demoBtn")

            # 1. Initial state
            assert page.locator("#dzEmpty").is_visible()
            assert not page.locator("#resultsBar").is_visible()
            assert page.locator("#gCount").inner_text() == "00"
            assert page.locator("#zipBtn").is_disabled()
            assert "画质别" in page.locator("#heroTitle").inner_text()

            # 2. Demo imgs -> compress
            page.click("#demoBtn")
            wait_done(page, 2)
            s = state(page)
            assert all(i["state"] == "done" for i in s["items"]), s
            first, second = s["items"]
            assert first["name"] == "压图样片-01.png" and second["name"] == "夜路样片-02.png"
            assert first["outName"] == "压图样片-01-slim.webp"
            assert second["outName"] == "夜路样片-02-slim.webp"
            assert 0 < first["outSize"] < first["size"]
            assert 0 < second["outSize"] < second["size"]
            assert (first["outW"], first["outH"]) == (2400, 1600)
            assert s["settings"]["format"] == "auto" and s["settings"]["quality"] == 82
            assert page.locator("#gaugeState").inner_text() == "已出片"
            assert page.locator("#gCount").inner_text() == "02"
            assert "省下" in page.locator("#resultsLine").inner_text()
            assert page.locator(".film-row").count() == 2
            assert not page.locator("#zipBtn").is_disabled()
            assert "打包下载 ZIP" in page.locator("#zipBtn").inner_text()

            # 3. Compare lightbox
            page.locator(".film-row").first.locator('[data-act="compare"]').click()
            expect(page.locator("#lightbox")).to_be_visible()
            assert page.locator("#lbBefore").get_attribute("src").startswith("blob:")
            assert page.locator("#lbAfter").get_attribute("src").startswith("blob:")
            metrics = page.locator("#lbMetrics").text_content()
            assert "压前" in metrics and "压后" in metrics and "WebP" in metrics
            page.locator("#cmpRange").evaluate("el => { el.value = 20; el.dispatchEvent(new Event('input', {bubbles:true})); }")
            clip = page.locator("#lbBefore").evaluate("el => getComputedStyle(el).clipPath")
            assert "80%" in clip, clip
            page.keyboard.press("Escape")
            expect(page.locator("#lightbox")).to_be_hidden()

            # 4. PNG + target-mode interplay, then 100 KB target
            page.click('[data-format="png"]')
            page.wait_for_timeout(350)
            wait_done(page, 2)
            assert all(i["outName"].endswith("-slim.png") for i in state(page)["items"])
            page.locator(".switch").click()
            assert state(page)["settings"]["format"] == "auto", "enabling target under PNG should switch to auto/WebP"
            assert state(page)["settings"]["targetOn"] is True
            assert page.locator("#quality").is_disabled()
            page.click('[data-target="100"]')
            page.wait_for_function("""() => {
                const s = window.__slimg.getState();
                return s.settings.targetKB === 100 && s.items.length === 2 &&
                  s.items.every(i => i.state === 'done' && i.targetKB === 100);
            }""", timeout=60000)
            s = state(page)
            assert all(i["state"] == "done" and i["targetKB"] == 100 and i["targetMet"] for i in s["items"]), s
            assert all(i["outSize"] <= 100 * 1024 for i in s["items"]), s
            assert all(i["outName"].endswith("-slim.webp") for i in s["items"])
            assert page.locator("#gaugeState").inner_text() == "已出片"

            # 5. Manual JPEG at Q60 with resize 1280
            page.locator(".switch").click()
            assert state(page)["settings"]["targetOn"] is False
            page.click('[data-format="jpeg"]')
            page.click('[data-edge="1280"]')
            page.locator("#quality").evaluate("el => { el.value = 60; el.dispatchEvent(new Event('input', {bubbles:true})); }")
            page.wait_for_function("window.__slimg.getState().settings.quality === 60 && window.__slimg.getState().settings.format === 'jpeg'")
            page.wait_for_timeout(350)
            page.wait_for_function("""() => {
                const s = window.__slimg.getState();
                return s.items.every(i => i.state === 'done' && i.outName.endsWith('-slim.jpg') && i.outQ === 60 && i.outW === 1280);
            }""", timeout=30000)
            s = state(page)
            assert [(i["outW"], i["outH"]) for i in s["items"]] == [(1280, 853), (1280, 1280)], s
            assert s["settings"]["maxEdge"] == 1280 and s["settings"]["quality"] == 60
            assert page.locator("#qualityBig").inner_text() == "60"

            # 6. Individual download
            with page.expect_download() as dl:
                page.locator(".film-row").first.locator('[data-act="download"]').click()
            d = dl.value
            assert d.suggested_filename == "压图样片-01-slim.jpg", d.suggested_filename
            p1 = tmp / "single.jpg"
            d.save_as(str(p1))
            assert p1.stat().st_size == s["items"][0]["outSize"]
            assert p1.read_bytes()[:3] == b"\xff\xd8\xff"

            # 7. Batch ZIP download and integrity
            with page.expect_download(timeout=20000) as dl:
                page.click("#zipBtn")
            d = dl.value
            assert d.suggested_filename.startswith("slimg-2张-") and d.suggested_filename.endswith(".zip"), d.suggested_filename
            zp = tmp / "batch.zip"
            d.save_as(str(zp))
            with zipfile.ZipFile(zp) as zf:
                assert zf.namelist() == ["压图样片-01-slim.jpg", "夜路样片-02-slim.jpg"], zf.namelist()
                assert zf.testzip() is None
                for info, item in zip(zf.infolist(), s["items"]):
                    assert info.file_size == item["outSize"]
                    data = zf.read(info.filename)
                    assert data[:3] == b"\xff\xd8\xff"

            # 8. Unsupported inputs are skipped with explicit reasons, valid one goes in
            page.click("#clearBtn")
            assert state(page)["items"] == []
            assert page.locator("#dzEmpty").is_visible()
            assert not page.locator("#resultsBar").is_visible()
            png_bytes = bytes.fromhex(
                "89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c489"
                "0000000d49444154789c6360f8cfc0f01f00050001ff89993d1d0000000049454e44ae426082"
            )
            page.set_input_files("#fileInput", files=[
                {"name": "notes.txt", "mimeType": "text/plain", "buffer": b"hello"},
                {"name": "phone.heic", "mimeType": "image/heic", "buffer": b"fake-heic"},
                {"name": "logo.svg", "mimeType": "image/svg+xml", "buffer": b"<svg xmlns='http://www.w3.org/2000/svg'/>"},
                {"name": "dot.png", "mimeType": "image/png", "buffer": png_bytes},
            ])
            wait_done(page, 1)
            note = page.locator("#skipNote").inner_text()
            assert "notes.txt" in note and "phone.heic" in note and "HEIC" in note and "logo.svg" in note, note
            s = state(page)
            assert len(s["items"]) == 1 and s["items"][0]["name"] == "dot.png", s
            assert len(s["skipped"]) == 3

            # 9. Corrupt image -> explicit error row, retry button, no crash
            page.click("#clearBtn")
            page.set_input_files("#fileInput", files=[
                {"name": "broken.jpg", "mimeType": "image/jpeg", "buffer": b"not really a jpeg"},
            ])
            wait_done(page, 1)
            s = state(page)
            assert s["items"][0]["state"] == "error"
            assert "解不开" in page.locator(".film-row .err-text").inner_text()
            assert page.locator('.film-row [data-act="retry"]').is_visible()
            assert page.locator("#zipBtn").is_disabled()
            assert "没压成" in page.locator("#gaugeState").inner_text() or page.locator("#gaugeState").inner_text() == "部分完成"

            # 10. Remove while another item is queued should not wedge the batch
            page.click("#clearBtn")
            page.click("#demoBtn")
            wait_done(page, 2)
            page.locator(".film-row").nth(1).locator('[data-act="remove"]').click()
            assert len(state(page)["items"]) == 1
            page.locator(".film-row").first.locator('[data-act="remove"]').click()
            assert state(page)["items"] == [] and page.locator("#dzEmpty").is_visible()

            # 11. No page errors, console errors or external requests (blob: is in-memory only)
            external = [r for r in requests if not (r == URL or r.startswith(("blob:", "data:")))]
            assert external == [], f"Unexpected external requests: {external}"
            assert errors == [], f"page errors: {errors}"
            assert console_errors == [], f"console errors: {console_errors}"
            ctx.close()

            # 12. Mobile layout: no horizontal overflow, card actions reachable
            mctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True, bypass_csp=True)
            mp = mctx.new_page()
            merr = []
            mp.on("pageerror", lambda e: merr.append(str(e)))
            mp.goto(URL)
            mp.wait_for_selector("#demoBtn")
            width_before = mp.evaluate("document.documentElement.scrollWidth - window.innerWidth")
            assert width_before <= 1, width_before
            mp.click("#demoBtn")
            wait_done(mp, 2)
            overflow = mp.evaluate("document.documentElement.scrollWidth - window.innerWidth")
            assert overflow <= 1, f"mobile horizontal overflow {overflow}px"
            assert mp.locator(".film-row").count() == 2
            mp.locator(".film-row").first.locator('[data-act="compare"]').tap()
            expect(mp.locator("#lightbox")).to_be_visible()
            mp.locator("#lbClose").tap()
            expect(mp.locator("#lightbox")).to_be_hidden()
            assert merr == [], merr
            mctx.close()

            browser.close()
            print("Slimg e2e: all checks passed")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()