from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.title = page.get_by_text("Products", exact=True)
        self.cart_badge = page.locator("[data-test='shopping-cart-badge']")

    def product(self, name: str):
        return self.page.locator("[data-test='inventory-item']").filter(has_text=name)

    def add_to_cart(self, name: str):
        self.product(name).get_by_role("button", name="Add to cart").click()

    def remove_from_cart(self, name: str):
        self.product(name).get_by_role("button", name="Remove").click()