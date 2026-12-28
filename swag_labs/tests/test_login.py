from playwright.sync_api import Page, expect
from swag_labs.pages.login_page import LoginPage
from swag_labs.pages.inventory_page import InventoryPage
import pytest


def test_login(login_page: LoginPage, page: Page):
    # Fill in the username and password fields
    login_page.login("standard_user", "secret_sauce")
    # Wait for navigation to the inventory page and verify the URL
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    # Verify that the title "Products" is visible on the inventory page
    expect(InventoryPage(page).title).to_be_visible()


@pytest.mark.parametrize(
    "username, password, message",
    [
        ("standard_user", "invalid_password", "Username and password do not match"),
        ("locked_out_user", "secret_sauce", "locked out"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
    ids=["wrong password", "locked user", "Empty Username", "Empty Password"],
)
def test_login_rejected(login_page: LoginPage, username: str, password: str, message: str):

    # Fill in the username and password fields with invalid credentials
    login_page.login(username, password)
    expect(login_page.error).to_contain_text(message)
    expect(login_page.login_button).to_be_visible()  # Verify that the login button is still visible


def test_login_slow_user(login_page: LoginPage, page: Page):
    # Fill in the username and password fields with slow user credentials
    login_page.login("performance_glitch_user", "secret_sauce")
    # Wait for navigation to the inventory page
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(InventoryPage(page).title).to_be_visible(timeout=15_000)  # Verify that the title "Products" is visible on the inventory page


