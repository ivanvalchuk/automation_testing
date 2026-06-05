from playwright.sync_api import Page, expect
from pages.home_page import HomePage

def test_home_page_is_opened(page: Page) -> None:
    home_page = HomePage(page)
    home_page.open("/clientdelay")
    page.get_by_role("button", name="Button Triggering Client Side").click()
    expect(page.get_by_text("Data calculated on the client side.")).to_be_visible(timeout=15000)
