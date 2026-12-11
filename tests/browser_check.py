"""Browser regression checks for the fictional static dashboard."""
import os
import subprocess
import sys
from pathlib import Path
from urllib.request import urlopen
import time
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
URL = "http://127.0.0.1:8765/"
server = subprocess.Popen([sys.executable, "-m", "http.server", "8765", "--bind", "127.0.0.1", "--directory", str(ROOT / "website")], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(40):
        try:
            with urlopen(URL, timeout=1) as response:
                if response.status == 200:
                    break
        except OSError:
            time.sleep(.25)
    else:
        raise RuntimeError("Preview server failed to start")
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
        for width, height in [(1280, 800), (375, 812)]:
            page = browser.new_page(viewport={"width":width,"height":height}, accept_downloads=True)
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto(URL)
            expect(page.get_by_role("heading", name="Explore emissions over time.")).to_be_visible()
            expect(page.locator(".notice")).to_contain_text("Fictional demonstration")
            expect(page.locator("#rows tr")).to_have_count(6)
            page.locator("#year").select_option("1990")
            page.locator("#region").select_option("Fictional North")
            expect(page.locator("#rows tr")).to_have_count(2)
            expect(page.locator("#count")).to_have_text("2")
            expect(page.locator("#mean")).to_have_text("6.00")
            page.locator("#search").fill("unmatched")
            expect(page.locator("#rows tr")).to_have_count(0)
            expect(page.locator("#export")).to_be_disabled()
            page.locator("#search").fill("")
            page.locator("#a").select_option("Aster")
            page.locator("#b").select_option("Birch")
            expect(page.locator("#comparison")).to_contain_text("difference (A − B): 4.00")
            with page.expect_download() as pending:
                page.locator("#export").click()
            download = pending.value
            assert download.suggested_filename == "fictional-emissions-demo.csv"
            csv = Path(download.path()).read_text()
            assert csv.startswith("fictional_economy,fictional_region,year,synthetic_per_capita")
            assert "Aster,Fictional North,1990,8" in csv
            assert "Cedar" not in csv
            page.reload()
            page.keyboard.press("Tab")
            expect(page.locator(".skip")).to_be_focused()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            assert not errors, errors
            page.close()
            print(f"PASS {width}x{height}: filters, comparison, export, keyboard, overflow, page errors")
        browser.close()
finally:
    server.terminate()
    server.wait(timeout=10)
