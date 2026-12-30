"""Exercise original concurrent search, modal/tabs, anchor, and dashboard in Chromium."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
ROOT=Path(__file__).resolve().parents[1]
LAB=ROOT/"docs/references/ui-ux-research-sources/interaction-evidence-lab-2026-11-26.html"

def main(out):
    out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as p:
        browser=p.chromium.launch()
        for width in (1024,390):
            page=browser.new_page(viewport={"width":width,"height":844},reduced_motion="reduce")
            errors=[]
            page.on("pageerror",lambda err:errors.append(str(err)))
            page.goto(LAB.as_uri())
            status=page.locator("#search-status")
            page.get_by_role("button",name="Search",exact=True).click()
            expect(status).to_have_attribute("data-state","pending")
            page.screenshot(path=str(out/f"{width}-search-pending.png"),full_page=True)
            page.locator("#query").fill("history")
            page.get_by_role("button",name="Search",exact=True).click()
            expect(status).to_have_text("1 results for history")
            page.wait_for_timeout(850)
            expect(page.locator("#results li")).to_have_text(["History timelines"])
            page.locator("#query").fill("math")
            page.get_by_role("button",name="Search",exact=True).click()
            expect(page.locator("#results-region")).to_have_attribute("aria-busy","true")
            page.locator("#cancel-search").click()
            expect(status).to_have_attribute("data-state","cancelled")
            expect(page.locator("#query")).to_be_focused()
            page.wait_for_timeout(850)
            expect(page.locator("#results li")).to_have_text(["History timelines"])
            page.locator("#query").fill("science")
            page.locator("#fail-next").check()
            page.get_by_role("button",name="Search",exact=True).click()
            expect(status).to_have_attribute("data-state","error")
            expect(page.locator("#results li")).to_have_text(["History timelines"])
            page.locator("#retry-search").click()
            expect(page.locator("#results li")).to_have_text(["Science review"])
            page.locator("#open-detail").click()
            expect(page.get_by_role("dialog")).to_be_visible()
            expect(page.locator("#close-detail")).to_be_focused()
            page.screenshot(path=str(out/f"{width}-modal.png"),full_page=True)
            page.keyboard.press("Escape")
            expect(page.get_by_role("dialog")).not_to_be_visible()
            expect(page.locator("#open-detail")).to_be_focused()
            page.locator("#query").fill("absent")
            page.get_by_role("button",name="Search",exact=True).click()
            expect(status).to_have_attribute("data-state","empty")
            expect(page.locator("#results li")).to_have_count(0)
            page.locator("#search-tab").focus()
            page.keyboard.press("ArrowRight")
            expect(page.locator("#reader-tab")).to_be_focused()
            expect(page.locator("#search-tab")).to_have_attribute("aria-selected","true")
            page.keyboard.press("Enter")
            expect(page.locator("#reader-panel")).to_be_visible()
            expect(page.locator("#anchor-status")).to_have_attribute("data-state","matched")
            for revision,state in (("shifted","matched"),("ambiguous","ambiguous"),("missing","missing"),("context","review-required")):
                page.locator("#revision").select_option(revision)
                expect(page.locator("#anchor-status")).to_have_attribute("data-state",state)
                expect(page.locator("#document-text mark")).to_have_count(1 if state=="matched" else 0)
            page.screenshot(path=str(out/f"{width}-unresolved-anchor.png"),full_page=True)
            page.locator("#export-anchor").click()
            expect(page.locator("#anchor-json")).to_contain_text("TextQuoteSelector")
            page.locator("#dashboard-tab").click()
            table=page.get_by_role("table",name="Exact counts and accuracy")
            expect(table).to_be_visible()
            expect(table.get_by_role("columnheader")).to_have_text(["Subject","Correct","Attempted","Accuracy"])
            expect(table.get_by_role("rowheader")).to_have_text(["Math","History","Science","Arts","Geography","Music"])
            expect(page.locator("#filter-status")).to_have_text("6 subjects; 11 correct of 20 recorded attempts; 55% accuracy; 2 incomplete subjects excluded")
            expect(page.locator("#bars meter")).to_have_count(3)
            for subject, cells, summary, value in (
                ("Math", ["Math","8","10","80%"], "1 subject; 8 correct of 10 recorded attempts; 80% accuracy; 0 incomplete subjects excluded", 0.8),
                ("Science", ["Science","0","0","N/A (No attempts)"], "1 subject; 0 correct of 0 recorded attempts; accuracy not available; 0 incomplete subjects excluded", None),
                ("Arts", ["Arts","0","5","0%"], "1 subject; 0 correct of 5 recorded attempts; 0% accuracy; 0 incomplete subjects excluded", 0),
                ("Geography", ["Geography","2","Not recorded","N/A (Incomplete counts)"], "1 subject; no complete count pairs; accuracy not available; 1 incomplete subject excluded", None),
                ("Music", ["Music","Not recorded","4","N/A (Incomplete counts)"], "1 subject; no complete count pairs; accuracy not available; 1 incomplete subject excluded", None),
            ):
                page.locator("#subject").select_option(subject)
                expect(page.locator("#data-rows tr")).to_have_count(1)
                expect(page.locator("#data-rows tr").locator("th,td")).to_have_text(cells)
                expect(page.locator("#filter-status")).to_have_text(summary)
                expect(page.locator("#bars p")).to_have_text(subject+": "+cells[-1])
                expect(page.locator("#bars meter")).to_have_count(0 if value is None else 1)
                if value is not None:
                    meter=page.locator("#bars meter")
                    expect(meter).to_have_attribute("aria-label",subject+" accuracy")
                    assert meter.evaluate("(el)=>el.value")==value
            page.locator("#subject").select_option("Language")
            expect(page.locator("#filter-status")).to_have_text("No matching subjects")
            expect(page.locator("#data-rows tr")).to_have_count(0)
            expect(page.locator("#bars meter")).to_have_count(0)
            page.locator("#clear-filter").click()
            expect(page.locator("#subject")).to_be_focused()
            expect(page.locator("#data-rows tr")).to_have_count(6)
            expect(page.locator("#filter-status")).to_have_text("6 subjects; 11 correct of 20 recorded attempts; 55% accuracy; 2 incomplete subjects excluded")
            page.screenshot(path=str(out/f"{width}-dashboard.png"),full_page=True)
            geometry=page.evaluate("""()=>({
                viewport:innerWidth,document:document.documentElement.scrollWidth,
                overflowingCells:[...document.querySelectorAll('#dashboard-panel th,#dashboard-panel td')]
                    .filter(cell=>cell.scrollWidth>cell.clientWidth)
                    .map(cell=>({text:cell.textContent,width:cell.clientWidth,scroll:cell.scrollWidth}))
            })""")
            assert geometry["document"]<=geometry["viewport"],geometry
            assert not geometry["overflowingCells"],geometry
            assert not errors,errors
            page.close()
        browser.close()
    print("Interaction lab: real Chromium desktop/mobile search races, cancellation/retry, manual tabs, modal focus restoration, anchor ambiguity, data filters and missing denominator passed")

if __name__=="__main__":
    main(Path(sys.argv[1]))
