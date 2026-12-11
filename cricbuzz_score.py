from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.cricbuzz.com/", wait_until="domcontentloaded")

    # 1. Take a screenshot of the initial page
    page.screenshot(path="cricbuzz_initial.png")

    # 2. Click the RSAW vs INDW match card (without hardcoding "- Tea")
    match_link = page.locator("a[href*='cricket-scores']").filter(has_text="RSAW").first
    match_link.click()
    page.wait_for_load_state("domcontentloaded")

    # 3. Click the "Scorecard" tab to load the full batting & bowling tables
    scorecard_tab = page.get_by_role("link", name="Scorecard").first
    scorecard_link = scorecard_tab.get_attribute("href")
    scorecard_tab.click()

    # Wait for the scorecard content to render
    page.wait_for_url("**/live-cricket-scorecard/**")
    page.wait_for_timeout(2000)

    # 4. Extract the full visible scorecard text (not just the tab label)
    content = page.locator("main, #page-wrapper, body").first.inner_text()

    # Clean up excessive blank lines
    cleaned_lines = [line.strip() for line in content.splitlines() if line.strip()]
    cleaned_content = "\n".join(cleaned_lines)

    # 5. Write link + full scorecard content to scorecard.txt using UTF-8
    with open("scorecard.txt", "w", encoding="utf-8") as paste_file:
        paste_file.write(f"Scorecard URL: https://www.cricbuzz.com{scorecard_link}\n")
        paste_file.write("=" * 60 + "\n\n")
        paste_file.write(cleaned_content)

    print("Scorecard saved to scorecard.txt!")
    browser.close()