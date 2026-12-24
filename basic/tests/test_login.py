from playwright.sync_api import Page, expect
from basic.pages.login_page import LoginPage



def test_login(page: Page):
    # Navigate to the login page
    login_page = LoginPage(page)
    login_page.goto()

    # Fill in the username and password fields
    login_page.login("standard_user", "secret_sauce")

    # Wait for navigation to the inventory page and verify the URL
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

    # Verify that the title "Products" is visible on the inventory page
    expect(page.get_by_text("Products", exact=True)).to_be_visible()

def test_login_invalid_credentials(page: Page):
    # Navigate to the login page
    login_page = LoginPage(page)
    login_page.goto()
    expect(page.get_by_role("button", name="Login")).to_be_visible()

    # Fill in the username and password fields with an invalid password
    login_page.login("standard_user", "invalid_password")   

    # Verify that an error message is displayed
    error = login_page.error
    expect(error).to_contain_text("Username and password do not match")

    #verify user didn't log in with invalid credentials
    expect(page.get_by_role("button", name="Login")).to_be_visible()


def test_login_locked_out_user(page: Page):
    # Navigate to the login page
    login_page = LoginPage(page)
    login_page.goto()
    expect(page.get_by_role("button", name="Login")).to_be_visible()

    # Fill in the username and password fields with a locked-out user
    login_page.login("locked_out_user", "secret_sauce")

    # Verify that an error message is displayed for the locked-out user
    error = login_page.error
    expect(error).to_contain_text("Sorry, this user has been locked out.")

    #verify user didn't log in with locked out credentials
    expect(page.get_by_role("button", name="Login")).to_be_visible()
