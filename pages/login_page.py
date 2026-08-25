from playwright.sync_api import Page, expect


class LoginPage:

    def __init__(self, page: Page):
        self.page = page

        self.username = page.get_by_placeholder("Username")
        self.password = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error_message = page.locator(".oxd-alert-content-text")
        self.required_message = page.get_by_text("Required").first

        #Forgot password link
        self.forgot_password_link = page.get_by_text("Forgot your password?")
        
    def open(self):
        self.page.goto(
            "https://opensource-demo.orangehrmlive.com/",
                wait_until="domcontentloaded"

        )

    def login(self, username, password):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()
        
    def verify_login_success(self):
        dashboard_heading = self.page.get_by_role("heading",name="Dashboard")
        expect(dashboard_heading).to_be_visible()
        
    def verify_login_error(self):
        expect(self.error_message).to_be_visible()
        expect(self.error_message).to_contain_text("Invalid credentials")
        
    def click_forgot_password(self):
        self.forgot_password_link.click()
        