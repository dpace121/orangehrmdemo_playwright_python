import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture
def page(request):

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False,
            slow_mo=1000
        )

        page = browser.new_page()

        page.set_default_timeout(10000)
        page.set_default_navigation_timeout(15000)

        yield page

        # Screenshot when test fails
        if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
            page.screenshot(
                path=f"reports/{request.node.name}.png",
                full_page=True
            )

        browser.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    setattr(item, "rep_" + report.when, report)