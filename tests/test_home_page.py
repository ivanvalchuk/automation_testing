from playwright.sync_api import Page
from pages.home_page import HomePage

def test_home_page_is_opened(page: Page) -> None:
    home_page = HomePage(page)
    home_page.open("/clientdelay")
