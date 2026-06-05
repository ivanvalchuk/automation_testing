from playwright.sync_api import Page

class HomePage:
    def __init__(self, page: Page) -> None:
        self.page = page
    
    def open(self, path: str = "/") -> None:
        self.page.goto(path)