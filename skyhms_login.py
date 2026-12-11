from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://login1.skyhms.in/login/")

    # 1. Log in
    page.get_by_placeholder("Property Id").fill("HFI")
    page.get_by_placeholder("User Id").fill("niyaz")
    page.locator("#userPwd").fill("*****")
    page.get_by_text("Log In", exact=True).locator("visible=true").click()

    # 2. Wait for Dashboard to load
    page.wait_for_url("**/Dashboard")

    # 3. Trigger #foe_link directly (bypasses 0x0 anchor visibility check) and capture new tab
    with page.expect_popup() as popup_info:
        page.locator("#foe_link").dispatch_event("click")

    # 4. Switch to the newly opened tab, take screenshot, and close browser
    front_office_page = popup_info.value
    front_office_page.wait_for_load_state("domcontentloaded")
    front_office_page.wait_for_timeout(3000)

    front_office_page.screenshot(path="front_office.png")
    browser.close()