from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

def test_dashboard_after_login(page: Page):
    
    #Login
    login_page = LoginPage(page)
    
    login_page.open()
    login_page.login("Admin","admin123")
    
    #Dashboard
    dashboard_page = DashboardPage(page)
    
    dashboard_page.verify_dashboard()
    dashboard_page.verify_quick_launch()
    dashboard_page.verify_time_at_work()
    dashboard_page.verify_my_actions()
    dashboard_page.verify_buzz_latest_posts()
    dashboard_page.verify_employees_on_leave()
    dashboard_page.verify_employee_distribution()
    dashboard_page.verify_employee_location()
    
    page.wait_for_timeout(10000)