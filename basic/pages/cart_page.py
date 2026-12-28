from playwright.sync_api import Page

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.items = page.locator("[data-test='inventory-item']")

    def item(self, name: str):
        return self.items.filter(has_text=name)
    