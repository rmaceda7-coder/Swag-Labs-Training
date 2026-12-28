import pytest
from playwright.sync_api import Page
from swag_labs.pages.login_page import LoginPage

@pytest.fixture
def login_page(page: Page):
    login_page = LoginPage(page)
    login_page.goto()
    return login_page
