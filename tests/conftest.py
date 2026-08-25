import pytest
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage


@pytest.fixture
def page(request):

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False,
            slow_mo=1000
        )

        page = browser.new_page()

        page.set_default_timeout(10000)
        page.set_default_navigation_timeout(20000)

        yield page

        # Screenshot when test fails
        if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
            page.screenshot(
                path=f"reports/{request.node.name}.png",
                full_page=True
            )

        browser.close()


@pytest.fixture
def logged_in_page(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("Admin", "admin123")
    login_page.verify_login_success()
    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    setattr(item, "rep_" + report.when, report)