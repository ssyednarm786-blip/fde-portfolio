from playwright.sync_api import sync_playwright

PAGE = """<p id=score>0</p>
<button onclick="score.textContent = +score.textContent + 1">Add point</button>"""

def click_score(times):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.set_content(PAGE)
        for _ in range(times):
            page.get_by_role("button", name="Add point").click()
        score = int(page.inner_text("#score"))
        browser.close()
    return score

if __name__ == "__main__":
    print("score:", click_score(5))
