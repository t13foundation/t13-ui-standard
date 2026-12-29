"""Run directly with Playwright for Python and its Chromium browser installed."""
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
GUIDE = (ROOT / "index.html").as_uri()


def check_guide(page):
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    for lang in ("pl", "en"):
        for width in (320, 390, 1440):
            page.set_viewport_size({"width": width, "height": 844})
            page.goto(GUIDE + f"#{lang}/map")
            page.reload()
            page.wait_for_selector(".tree")
            assert page.locator(".tree .row").count() == 10
            position = page.locator("h1").bounding_box()
            page.keyboard.press("Tab")
            assert page.evaluate("document.activeElement.id") == "skip"
            assert page.locator("h1").bounding_box() == position
            page.keyboard.press("Enter")
            assert page.evaluate("document.activeElement.id") == "content"
            page.locator(f'main a[href="#{lang}/critique"]').click()
            page.locator(f'main a[href="#{lang}/antipatterns"]').first.click()
            page.locator("#jump").click()
            page.keyboard.press("Enter")
            assert page.locator("details[open]").count() == 20
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            query = page.locator("#query")
            for term, topic in [("16/24", "scale"), ("export", "install"), ("MITNC", "license")]:
                query.fill(term)
                assert page.locator(f'main a[href="#{lang}/{topic}"]').count()
            query.fill("AP-06")
            page.locator(f'main a[href="#{lang}/antipatterns/AP-06"]').click()
            page.reload()
            page.wait_for_selector("#AP-06[open]")
            query.fill("a")
            query.press("Backspace")
            assert page.evaluate("document.activeElement.id") == "query"
            assert page.locator("#status").inner_text()
            query.fill("VIS-")
            page.locator("#en" if lang == "pl" else "#pl").click()
            assert query.input_value() == "VIS-"
            assert page.locator("details").count() == 9
            page.go_back()
            page.wait_for_function("document.querySelector('#query').value === 'VIS-'")
            query.press("Escape")
            page.locator("#en" if lang == "pl" else "#pl").click()
            assert page.locator("#AP-06[open]").count() == 1
            page.go_back()
            page.go_back()
            page.wait_for_function("document.querySelector('#query').value === 'AP-06'")
    assert not errors, errors


def check_brand(page):
    page.goto(GUIDE + "#pl/critique")
    page.wait_for_selector("#skill")
    brand = page.get_by_role("link", name="T13 UI Standard", exact=True)
    assert brand.locator("svg").is_visible()
    for width in (320, 390, 577, 897, 1360):
        page.set_viewport_size({"width": width, "height": 844})
        for size in ("100%", "200%"):
            page.evaluate("size => document.documentElement.style.fontSize = size", size)
            assert brand.locator("span").evaluate("""label => {
                const text = label.getBoundingClientRect();
                const lang = document.querySelector(".languages").getBoundingClientRect();
                return text.height <= 2 * parseFloat(getComputedStyle(label).lineHeight) + 1
                    && (text.right <= lang.left || text.bottom <= lang.top);
            }"""), (width, size)
    brand.click()
    page.wait_for_selector(".tree")
    assert page.url.endswith("#pl/map")


def check_measurement(page):
    measure = (ROOT / "tools/measure.js").read_text(encoding="utf-8")
    page.set_content('<div><button style="width:160px;height:60px">Save</button></div>'
                     '<p style="width:130px"><a href="#">A link across several short lines</a></p>')
    page.evaluate("""() => document.querySelector("div").attachShadow({mode:"open"})
                  .innerHTML = "<slot></slot>" """)
    target = page.locator("button").element_handle()
    assert all(page.evaluate(measure, target)["hits"])
    page.evaluate("""() => document.body.insertAdjacentHTML("beforeend",
        '<div style="position:fixed;left:8px;top:8px;width:160px;height:60px"></div>')""")
    assert not any(page.evaluate(measure, target)["hits"])
    link = page.evaluate(measure, page.locator("a").element_handle())
    page.evaluate("""() => {
        document.querySelector("button").style.width = "400px";
        document.querySelector("body > div:last-child").style.width = "12px";
    }""")
    assert page.evaluate(measure, target)["hits"] == [True, False, True, True, True]
    assert link["fragments"] > 1
    assert all(item["centre"] for item in link["fragmentHits"])


if __name__ == "__main__":
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        check_guide(browser.new_page())
        check_brand(browser.new_page())
        check_measurement(browser.new_page())
        browser.close()
