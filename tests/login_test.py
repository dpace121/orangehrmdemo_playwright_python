from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


# TC01 - Valid Login
def test_valid_login(page: Page):

    login_page = LoginPage(page)

    login_page.open()
    login_page.login("Admin", "admin123")

    expect(page).to_have_url(
        "https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index"
    )

    expect(
        page.get_by_role("heading", name="Dashboard")
    ).to_be_visible()


# TC02 - Invalid Password
def test_invalid_password(page: Page):

    login_page = LoginPage(page)

    login_page.open()
    login_page.login("Admin", "wrongpassword")

    expect(
        login_page.error_message
    ).to_be_visible()


# TC03 - Invalid Username
def test_invalid_username(page: Page):

    login_page = LoginPage(page)

    login_page.open()
    login_page.login("WrongUser", "admin123")

    expect(
        login_page.error_message
    ).to_be_visible()


# TC04 - Empty Username and Password
def test_empty_login(page: Page):

    login_page = LoginPage(page)

    login_page.open()
    login_page.login("", "")

    expect(
        page.get_by_text("Required").first
    ).to_be_visible()


# TC05 - Empty Username
def test_empty_username(page: Page):

    login_page = LoginPage(page)

    login_page.open()
    login_page.login("", "admin123")

    expect(
        page.get_by_text("Required").first
    ).to_be_visible()


# TC06 - Empty Password
def test_empty_password(page: Page):

    login_page = LoginPage(page)

    login_page.open()
    login_page.login("Admin", "")

    expect(
        page.get_by_text("Required").first
    ).to_be_visible()