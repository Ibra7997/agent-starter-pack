from playwright.sync_api import Page, expect, sync_playwright

def test_tooltips(page: Page):
    page.goto("http://localhost:3000")

    # Wait for the app to load
    page.wait_for_selector(".console-container")

    # Hover over the Connect button to trigger the tooltip
    connect_button = page.locator(".action-button.connect-toggle")
    connect_button.hover(force=True)

    # Playwright's hover doesn't natively screenshot the OS-level tooltip rendered by the `title` attribute.
    # However, we can verify the attribute exists in the DOM, which is what triggers the tooltip.
    expect(connect_button).to_have_attribute("title", "Connect")
    expect(connect_button).to_have_attribute("aria-label", "Connect")

    # Hover over the Mic button
    mic_button = page.locator(".action-button.mic-button")
    mic_button.hover(force=True)
    expect(mic_button).to_have_attribute("title", "Mute microphone")
    expect(mic_button).to_have_attribute("aria-label", "Mute microphone")

    # Take a screenshot of the app
    page.screenshot(path="verification.png")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            test_tooltips(page)
            print("Successfully verified tooltips attributes.")
        finally:
            browser.close()
