"""Run real Chromium checks and collect screenshots; no financial requests."""

from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output" / "visual-qa"
OUT.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    errors = []
    external = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    def route_request(route):
        if route.request.url.startswith(("http://", "https://")):
            external.append(route.request.url)
            route.abort()
        else:
            route.continue_()
    page.route("**/*", route_request)
    page.goto((ROOT / "docs/demo/runtime-replay.html").as_uri())
    assert page.locator("#counter").inner_text() == "1 / 10"
    page.locator("#next").click()
    assert page.locator("#qualified").inner_text() == "1 / 2"
    page.locator("#back").click()
    assert page.locator("#qualified").inner_text() == "0 / 2"
    page.locator("#play").click()
    page.wait_for_function("document.getElementById('counter').textContent !== '1 / 10'")
    page.locator("#pause").click()
    paused = page.locator("#counter").inner_text()
    page.wait_for_timeout(1000)
    assert page.locator("#counter").inner_text() == paused
    page.locator("#progress").press("End")
    assert page.locator("#phase").inner_text() == "FROZEN"
    assert page.locator("#next").is_disabled()
    page.locator("#session").select_option("1")
    assert page.locator("#duration").inner_text() == "5 hours of reference overlap"
    assert page.locator(".hour.overlap").count() == 5
    page.locator("#session").select_option("2")
    assert page.locator("#duration").inner_text() == "4 hours of reference overlap"
    assert page.locator("#ist").inner_text() == "IST: 17:30–21:30"
    page.screenshot(path=str(OUT / "dashboard-desktop.png"), full_page=True)
    page.set_viewport_size({"width": 390, "height": 844})
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.screenshot(path=str(OUT / "dashboard-mobile.png"), full_page=True)
    page.locator("#reset").click()
    assert page.locator("#phase").inner_text() == "STANDBY"
    page.goto((ROOT / "docs/demo/evidence-flow.html").as_uri())
    page.locator("#next").click()
    assert page.locator("#counter").inner_text() == "DEMO 02 / 9"
    page.locator("#block").click()
    assert page.locator("#next").is_disabled()
    assert page.locator("#play").is_disabled()
    page.locator("#reset").click()
    assert page.locator("#counter").inner_text() == "DEMO 01 / 9"
    page.set_viewport_size({"width": 1280, "height": 900})
    page.screenshot(path=str(OUT / "architecture-demo.png"), full_page=True)
    page.goto((ROOT / "output/demo.html").as_uri())
    assert "SYNTHETIC ONLY" in page.locator("body").inner_text()
    page.screenshot(path=str(OUT / "generated-report.png"), full_page=True)
    for path in sorted((ROOT / "docs/assets").glob("*.svg")):
        page.goto(path.as_uri())
        assert page.locator("svg").count() == 1, path.name
        assert page.locator("parsererror").count() == 0, path.name
        page.locator("svg").screenshot(path=str(OUT / (path.stem + ".png")))
    assert not errors, errors
    assert not external, external
    browser.close()
print("Browser checks passed: replay, controls, DST dates, mobile layout, offline boundary, generated report and SVG rendering.")
