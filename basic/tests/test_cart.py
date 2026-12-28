from playwright.sync_api import Page, expect
from basic.pages import cart_page
from basic.pages.login_page import LoginPage
from basic.pages.inventory_page import InventoryPage
from basic.pages.cart_page import CartPage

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

def test_cart_shows_added_items(login_page: LoginPage, page: Page):
    # Log in with valid credentials
    login_page.login("standard_user", "secret_sauce")
    inventory = InventoryPage(page)
    inventory.add_to_cart("Sauce Labs Backpack")
    # open the cart page
    inventory.open_cart()
    cart = CartPage(page)
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    expect(cart.items).to_have_count(1)
    # check that the backpack is present in the cart
    backpack = cart.item("Sauce Labs Backpack")
    expect(backpack).to_be_visible()
