from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.pim_page import PIMPage


# TC01 - Add Employee
def test_add_employee(page: Page):

    login_page = LoginPage(page)
    login_page.open()
    login_page.login("Admin", "admin123")

    pim_page = PIMPage(page)
    pim_page.open()
    pim_page.add_employee("Gyan", "Doe")

    pim_page.verify_employee_added()
    page.wait_for_timeout(5000)

# TC02 - Search Employee
def test_search_employee(page: Page):

    login_page = LoginPage(page)
    login_page.open()
    login_page.login("Admin", "admin123")

    pim_page = PIMPage(page)
    pim_page.open()
    pim_page.search_employee("Gyan")

    pim_page.verify_employee_found("Gyan")
    
    page.wait_for_timeout(5000)

def test_edit_employee(page: Page):

    login_page = LoginPage(page)
    pim_page = PIMPage(page)

    # Login
    login_page.open()
    login_page.login("Admin", "admin123")

    # Open PIM
    pim_page.open()

    # Search Employee
    pim_page.search_employee("Anup Automation")

    # Open Employee
    pim_page.open_employee("Anup Automation")

    # Verify Personal Details Page
    pim_page.verify_personal_details_page()

    # Edit Employee
    pim_page.edit_employee(
        "Anup",
        "Doe"
    )

    # Verify Update
    pim_page.verify_employee_updated(
        "Anup",
        "Doe"
    )
    
def test_delete_employee(page: Page):
    login_page = LoginPage(page)
    pim_page = PIMPage(page)
    
    login_page.open()
    login_page.login("Admin", "admin123")
    
    pim_page.open()
    
    pim_page.search_employee("Doe")
    
    pim_page.delete_employee("Doe")
    
    pim_page.verify_employee_deleted("Doe")

def test_cancel_delete_employee(page: Page):
    login_page = LoginPage(page)
    pim_page = PIMPage(page)
    
    login_page.open()
    login_page.login("Admin","admin123")
    
    pim_page.open()
    pim_page.search_employee("Charlotte Smith")
    
    pim_page.cancel_delete_employee("Charlotte Smith")
    pim_page.verify_employee_exists("Charlotte Smith")
    
def test_search_non_existing_employee(page: Page):
    
    login_page = LoginPage(page)
    pim_page = PIMPage(page)
    
    #Login
    login_page.open()
    login_page.login("Admin", "admin123")
    
    #Open PIM
    pim_page.open()
    
    #Search non-existing employee
    pim_page.search_non_existing_employee("XYZ123")
    
    #Verify employee not found
    pim_page.verify_employee_not_found()
    
def test_add_employee_required_fields(page: Page):

    login_page = LoginPage(page)
    pim_page = PIMPage(page)

    # Login
    login_page.open()
    login_page.login(
        "Admin",
        "admin123"
    )

    # Open PIM
    pim_page.open()

    # Add Employee without entering required fields
    pim_page.add_employee_without_required_fields()

    # Verify required field validation
    pim_page.verify_required_field_validation()