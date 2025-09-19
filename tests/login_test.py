from pages.login_page import LoginPage
from pages.home_page import HomePage

#TC1: Test login success with valid credentials
def test_successful_login(page, email="indulax.88@gmail.com", password="Kiss@2567"):
    login_page = LoginPage(page)
    home_page = HomePage(page)
    login_page.navigate()
    login_page.login(email, password)
    home_page.close_popup()
    home_page.verify_login_success()
    home_page.logout()
    login_page.take_screenshot("Logout")

#TC2: Test login fails with empty credentials
def test_login_fails_with_empty_credentials(page, email="", password=""):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login(email, password)
    login_page.validate_email_password_required()

#TC3: Test login fails with invalid username
def test_login_fails_with_invalid_email(page, email="indulax", password="612345"):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.validate_incorrect_email(email, password)

#TC4: Test login fails with invalid password
def test_login_fails_with_invalid_password(page, email="indulax.88@gmail.com", password="612345"):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.validate_incorrect_password(email, password)