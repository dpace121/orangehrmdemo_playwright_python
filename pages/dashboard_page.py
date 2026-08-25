from playwright.sync_api import Page, expect


class DashboardPage:

    def __init__(self, page: Page):
        self.page = page

        self.dashboard_heading = page.get_by_role(
            "heading",
            name="Dashboard"
        )

        self.quick_launch = page.get_by_text(
            "Quick Launch"
        )

        self.time_at_work = page.get_by_text(
            "Time at Work"
        )
        self.punched_out_label = page.get_by_text("Punched Out", exact=False)

        self.my_actions = page.get_by_text("My Actions")
        self.buzz_latest_posts = page.get_by_text("Buzz Latest Posts")
        self.employees_on_leave = page.get_by_text("Employees on Leave Today")
        self.employee_distribution = page.get_by_text(
            "Employee Distribution by Sub Unit"
        )
        self.employee_location = page.get_by_text(
            "Employee Distribution by Location"
        )

    def verify_dashboard(self):
        expect(self.dashboard_heading).to_be_visible()

    def verify_quick_launch(self):
        expect(self.quick_launch).to_be_visible()

    def verify_time_at_work(self):
        expect(self.time_at_work).to_be_visible()
    def verify_punched_out(self):
        expect(self.punched_out).to_be_visible()
        
    def verify_my_actions(self):
        expect(self.my_actions).to_be_visible()

    def verify_buzz_latest_posts(self):
        expect(self.buzz_latest_posts).to_be_visible()

    def verify_employees_on_leave(self):
        expect(self.employees_on_leave).to_be_visible()

    def verify_employee_distribution(self):
        expect(self.employee_distribution).to_be_visible()

    def verify_employee_location(self):
        expect(self.employee_location).to_be_visible()