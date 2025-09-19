import datetime
import os
from playwright.sync_api import Page, expect

class LoginPage:
    #init method to declare all the locators in Login page
    def __init__(self, page: Page):
        self.page = page
        self.url = "https://v2.zenclass.in/login"
        self.email_selector = 'role=textbox[name="Email"]'
        self.password_selector = 'role=textbox[name="Password"]'
        self.sign_in_selector = 'role=button[name="Sign in"]'
        self.email_input = page.get_by_role("textbox", name="Email")
        self.password_input = page.get_by_role("textbox", name="Password")
        self.sign_in_button = page.get_by_role("button", name="Sign in")
        self.email_password_required_errortext = page.get_by_text("Email and password required!")
        self.email_incorrect_errortext = page.get_by_text("*Incorrect email!")
        self.password_incorrect_errortext = page.get_by_text("Incorrect password!")

    #Method to navigate to Zen portal
    def navigate(self):
        try:
            self.page.goto(self.url)
        except (Exception, TimeoutError) as e:
            print(f"Caught error: {e}")

    #Method to click on the Sign in button
    def click_sign_in(self):
        try:
            self.page.wait_for_selector(self.sign_in_selector, state='visible', timeout=3000)
            self.sign_in_button.click()
            self.take_screenshot("Click on login")
        except (Exception, TimeoutError) as e:
            print(f"Caught error: {e}")

    #Method to fill in email address
    def fill_email(self, email:str):
        try:
            self.page.wait_for_selector(self.email_selector, state='visible', timeout=3000)
            self.email_input.fill(email)
        except (Exception, TimeoutError) as e:
            print(f"Caught error: {e}")

    #Method to fill in password
    def fill_password(self, password:str):
        try:
            self.page.wait_for_selector(self.password_selector, state='visible', timeout=3000)
            self.password_input.fill(password)
        except (Exception, TimeoutError) as e:
            print(f"Caught error: {e}")

    #Method to login
    def login(self, email: str, password: str):
        try:
            self.fill_email(email)
            self.fill_password(password)
            self.click_sign_in()
        except (Exception, TimeoutError) as e:
            print(f"Caught error: {e}")

    #Method to validate error message when no email or password is filled in
    def validate_email_password_required(self):
        try:
            self.click_sign_in()
            expect(self.email_password_required_errortext).to_be_visible(timeout=3000)
        except (Exception, TimeoutError) as e:
            print(f"Caught error: {e}")

    #Method to validate incorrect email error text
    def validate_incorrect_email(self, email:str, password: str):
        try:
            self.login(email, password)
            expect(self.email_incorrect_errortext).to_be_visible(timeout=3000)
        except (Exception, TimeoutError) as e:
            print(f"Caught error: {e}")

    # Method to validate incorrect password error text
    def validate_incorrect_password(self, email: str, password: str):
        try:
            self.login(email, password)
            expect(self.password_incorrect_errortext).to_be_visible(timeout=3000)
        except (Exception, TimeoutError) as e:
            print(f"Caught error: {e}")

    #Method to take screenshot
    def take_screenshot(self, filename_prefix):
        os.makedirs("screenshots", exist_ok=True)
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshots/{filename_prefix}_{timestamp}.png"
        self.page.screenshot(path=filename)
        print(f"Screenshot saved as {filename}")
