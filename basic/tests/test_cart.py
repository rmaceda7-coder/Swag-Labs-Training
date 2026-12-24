from playwright.sync_api import Page, expect
from basic.pages.login_page import LoginPage
from basic.pages.inventory_page import InventoryPage

def test_add_to_cart(login_page: LoginPage, page: Page):
    # Log in with valid credentials
    login_page.login("standard_user", "secret_sauce")

    inventory = InventoryPage(page)
    inventory.add_to_cart("Sauce Labs Backpack")

    backpack = inventory.product("Sauce Labs Backpack")
    expect(backpack.get_by_role("button", name="Remove")).to_be_visible()
    expect(inventory.cart_badge).to_have_text("1")

def test_remove_from_cart(login_page: LoginPage, page: Page):
    # Log in with valid credentials
    login_page.login("standard_user", "secret_sauce")
    inventory = InventoryPage(page)
    inventory.add_to_cart("Sauce Labs Backpack")
    expect(inventory.cart_badge).to_have_text("1")
    inventory.remove_from_cart("Sauce Labs Backpack")
    expect(inventory.cart_badge).to_have_count(0)
    backpack = inventory.product("Sauce Labs Backpack")
    expect(backpack.get_by_role("button", name="Add to cart")).to_be_visible()
