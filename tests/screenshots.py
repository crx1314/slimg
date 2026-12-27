#!/usr/bin/env python3
"""Regenerate README screenshots. Usage: python tests/screenshots.py"""
from __future__ import annotations

import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
URL = (ROOT / "index.html").as_uri()
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)
BUNDLED = os.environ.get("PLAYWRIGHT_USE_BUNDLED") == "1"


def launch(p):
    if BUNDLED:
        return p.chromium.launch(headless=True)
    for exe in ("/usr/local/bin/chromium", "/usr/bin/chromium", "/usr/bin/chromium-browser"):
        if Path(exe).exists():
            return p.chromium.launch(headless=True, executable_path=exe, args=["--no-sandbox", "--disable-dev-shm-usage"])
    return p.chromium.launch(headless=True)


def settle(page):
    page.wait_for_function("""() => {
        const s = window.__slimg.getState();
        return s.items.length === 2 && s.items.every(i => i.state === 'done');
    }""", timeout=45000)
    page.wait_for_timeout(3200)  # let toast fade and transitions settle


def main():
    with sync_playwright() as p:
        browser = launch(p)
        ctx = browser.new_context(viewport={"width": 1440, "height": 1000}, device_scale_factor=1, bypass_csp=True)
        page = ctx.new_page()
        page.goto(URL)
        page.wait_for_selector("#demoBtn")
        page.click("#demoBtn")
        settle(page)
        page.screenshot(path=str(OUT / "screenshot-desktop.png"), full_page=True)

        # Compare lightbox
        page.locator(".film-row").first.locator('[data-act="compare"]').click()
        page.wait_for_timeout(600)
        page.screenshot(path=str(OUT / "screenshot-compare.png"), full_page=False)
        page.keyboard.press("Escape")

        # Target-size mode
        page.locator(".switch").click()
        page.click('[data-target="100"]')
        page.wait_for_function("""() => {
            const s = window.__slimg.getState();
            return s.items.length === 2 && s.items.every(i => i.state === 'done' && i.targetKB === 100);
        }""", timeout=60000)
        page.wait_for_timeout(3200)
        page.screenshot(path=str(OUT / "screenshot-target.png"), full_page=True)
        ctx.close()

        # Mobile
        mctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True, bypass_csp=True)
        mp = mctx.new_page()
        mp.goto(URL)
        mp.wait_for_selector("#demoBtn")
        mp.tap("#demoBtn")
        settle(mp)
        mp.screenshot(path=str(OUT / "screenshot-mobile.png"), full_page=True)
        mctx.close()
        browser.close()
    print("Screenshots written to", OUT)


if __name__ == "__main__":
    main()