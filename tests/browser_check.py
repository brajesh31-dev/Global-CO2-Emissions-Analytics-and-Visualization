"""Check the fictional dashboard under its Pages project subpath."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory
from threading import Thread
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PROJECT = "Global-CO2-Emissions-Analytics-and-Visualization"
LIVE = f"https://brajesh31-dev.github.io/{PROJECT}/"
SITE_FILES = ("index.html", "styles.css", "app.js")
ARTIFACT_FILES = (*SITE_FILES, "robots.txt")


def build_artifact(output):
    """Copy only the cleared public demo and write its noindex crawler policy."""
    output.mkdir(parents=True)
    for name in SITE_FILES:
        source = ROOT / "website" / name
        if source.is_symlink() or not source.is_file():
            raise ValueError(f"Missing or invalid demo file: {name}")
        copyfile(source, output / name)
    html = (output / "index.html").read_text(encoding="utf-8")
    if "Fictional demonstration" not in html or 'content="noindex"' not in html:
        raise ValueError("The demo must retain its fictional disclosure and noindex")
    (output / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    if {path.name for path in output.iterdir()} != set(ARTIFACT_FILES):
        raise ValueError("Unexpected file in the fictional artifact")


def verify(browser, url, artifact, width, height):
    with browser.new_context(viewport={"width": width, "height": height}, accept_downloads=True) as context:
        page = context.new_page()
        errors, outside, bad_responses = [], [], []
        base = urlsplit(url)

        def route(request):
            target = urlsplit(request.request.url)
            allowed = (
                (target.scheme, target.netloc) == (base.scheme, base.netloc)
                and target.path.startswith(base.path)
                and target.path.removeprefix(base.path) in ("", *ARTIFACT_FILES)
            )
            if allowed:
                request.continue_()
            else:
                outside.append(request.request.url)
                request.abort()

        page.route("**/*", route)
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("response", lambda response: bad_responses.append(response.url) if response.status >= 400 else None)
        assert page.goto(url).ok
        for asset in ARTIFACT_FILES:
            response = context.request.get(url + asset, max_redirects=0)
            assert response.ok and response.body() == (artifact / asset).read_bytes(), asset

        expect(page.get_by_role("heading", name="Explore emissions over time.")).to_be_visible()
        expect(page.locator(".notice")).to_contain_text("Fictional demonstration")
        expect(page.locator('meta[name="robots"]')).to_have_attribute("content", "noindex")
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
        csv = Path(download.path()).read_text(encoding="utf-8")
        assert csv.startswith("fictional_economy,fictional_region,year,synthetic_per_capita")
        assert "Aster,Fictional North,1990,8" in csv
        assert "Cedar" not in csv
        page.reload()
        page.keyboard.press("Tab")
        expect(page.locator(".skip")).to_be_focused()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        assert not errors and not outside and not bad_responses, (errors, outside, bad_responses)
        print(f"PASS {width}x{height}: exact fictional files, no external requests, filters, CSV, keyboard")


def check(url, artifact):
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
        try:
            for width, height in ((1280, 800), (375, 812)):
                verify(browser, url, artifact, width, height)
        finally:
            browser.close()


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--live", action="store_true")
    mode.add_argument("--build-artifact", type=Path)
    args = parser.parse_args()
    if args.build_artifact:
        build_artifact(args.build_artifact)
        return
    with TemporaryDirectory() as tmp:
        artifact = Path(tmp) / PROJECT
        build_artifact(artifact)
        if args.live:
            check(LIVE, artifact)
            return
        serve = partial(SimpleHTTPRequestHandler, directory=tmp)
        with ThreadingHTTPServer(("127.0.0.1", 0), serve) as server:
            thread = Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                check(f"http://127.0.0.1:{server.server_port}/{PROJECT}/", artifact)
            finally:
                server.shutdown()
                thread.join()


if __name__ == "__main__":
    main()
