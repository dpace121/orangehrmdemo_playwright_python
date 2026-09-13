from playwright.sync_api import Page, expect

class PIMPage:
    
    def __init__(self, page:Page):
        self.page = page
        
        #Navigation
        self.pim_menu_item = page.get_by_role("link", name="PIM")
        
        #Add Employee page
        self.add_button = page.get_by_role("button", name="Add")
        self.first_name_input = page.get_by_placeholder("First Name")
        self.last_name_input = page.get_by_placeholder("Last Name")
        # self.save_button = page.get_by_role("button", name="Save")
        # self.success_toast = page.get_by_text("Successfully Saved")
        
        self.save_button = page.get_by_role(
            "button",
            name="Save"
        ).first
        
        self.success_toast = page.get_by_text("Successfully Saved")
        
        #Personal Details Page
        self.personal_details_heading = page.get_by_role("heading",name="Personal Details")
        
        #Employee List/Search
        self.employee_name_input = page.get_by_placeholder("Type for hints...").first
        self.search_button = page.get_by_role("button", name="Search")
        self.employee_list_rows = page.locator("div.oxd-table-card")
        
        #Delete locators
      
        self.confirm_delete_button = page.get_by_role(
            "button", name="Yes, Delete"
        )
        
        self.required_message = page.get_by_text(
            "Required",
            exact=True
        )
        
    def open(self):
        self.pim_menu_item.click()
        
    def add_employee(self, first_name: str, last_name:str):
        self.add_button.click()
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.save_button.click()
        expect(self.success_toast).to_be_visible(timeout=10000)
        self.page.wait_for_url("**/viewPersonalDetails/**", timeout=15000)

    def verify_employee_added(self):
        expect(self.personal_details_heading).to_be_visible()

    #Required Field Validation
    def add_employee_without_required_fields(self):
        self.add_button.click()
        self.save_button.click()
        
    def verify_required_field_validation(self):
        expect(
            self.required_message
        ).to_have_count(
            2, 
            timeout=10000
        )

    def search_employee(self, name: str):
        self.employee_name_input.fill(name)
        suggestion = self.page.get_by_role("option").first
        expect(suggestion).to_be_visible(timeout=10000)
        suggestion.click()
        # self.page.keyboard.press("Enter")
        self.search_button.click()

    def verify_employee_found(self, name:str):
        expect(self.employee_list_rows.first).to_be_visible(timeout=10000)
        expect(self.employee_list_rows.first).to_contain_text(name)
        
    def open_employee(self, name: str):

        employee_row = self.employee_list_rows.filter(
            has_text=name
        ).first

        expect(employee_row).to_be_visible(
            timeout=10000
        )

        employee_row.get_by_text(
            name,
            exact=False
        ).first.click()

    def verify_personal_details_page(self):

        expect(
            self.personal_details_heading
        ).to_be_visible(timeout=10000)
    
    def edit_employee(self, first_name:str, last_name:str):
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
    # Verify values before saving
        expect(
            self.first_name_input
        ).to_have_value(first_name)

        expect(
            self.last_name_input
        ).to_have_value(last_name)

        # Personal Details has multiple Save buttons.
        # Locate the Save button for the Employee Details form.
        personal_form = self.page.locator(
            "form"
        ).filter(
            has_text="Employee Full"
        )

        personal_form.get_by_role(
            "button",
            name="Save"
        ).click()
        
    def verify_employee_updated(self, first_name: str, last_name:str):
        
        expect(
            self.first_name_input
        ).to_have_value(first_name)
        
        expect(
            self.last_name_input
        ).to_have_value(last_name)

    def delete_employee(self, name:str):
        row = self.employee_list_rows.filter(
            has_text = name
        ).first
        
        expect(row).to_be_visible()
        
        row.get_by_role("button").last.click()
        
        expect(
            self.confirm_delete_button
        ).to_be_visible(timeout=10000)
        
        self.confirm_delete_button.click()
        
    def verify_employee_deleted(self, name: str):
        row = self.employee_list_rows.filter(
            has_text=name
        )
        
        expect(row).to_have_count(0, timeout=10000)
    
    def cancel_delete_employee(self, name):

        row = self.page.locator(".oxd-table-row").filter(
        has_text=name
    )

        expect(row).to_be_visible()

        row.locator("button").last.click()

        self.page.get_by_role(
        "button", name="Cancel"
    ).click()
        
    def verify_employee_exists(self, name):
        row = self.page.locator(".oxd-table-row").filter(
            has_text=name
        )
        
        expect(row).to_be_visible()
    
    def search_non_existing_employee(
        self,
        name: str
    ):

        self.employee_name_input.fill(name)

        self.search_button.click()
        
    def verify_employee_not_found(self):
        expect(
            self.page.get_by_text("No Records Found")
        .first).to_be_visible(timeout=10000)