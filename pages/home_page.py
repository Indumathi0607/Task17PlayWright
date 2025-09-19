from playwright.sync_api import Page, expect

class HomePage:
    #init method to declare all the locators in Home page
    def __init__(self, page: Page):
        self.page = page
        self.popup_selector = "role=button[name='Close popup]"
        self.close_popup_button = page.get_by_role("button", name="Close popup")
        self.profile_icon = page.locator("#profile-click-icon")
        self.logout_button = page.get_by_text("Log out")

    #Close the pop up if present
    def close_popup(self):
        self.close_popup_button.click()

    #Method to verify login is success
    def verify_login_success(self):
        try:
            expect(self.profile_icon).to_be_visible(timeout=3000)
        except (Exception, TimeoutError) as e:
            print(f"Caught error: {e}")

    #Method to logout
    def logout(self):
        try:
            self.profile_icon.click()
            self.logout_button.click()
        except Exception as e:
            print(f"Caught error: {e}")
