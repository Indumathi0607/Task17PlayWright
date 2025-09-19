import os
from _pydatetime import datetime

import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def browser():
    # Start Playwright once per test session
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    yield browser #pass the browser to test execution

    # Teardown code to stop Playwright after all tests finish
    browser.close()
    playwright.stop()


@pytest.fixture
def page(browser):
    # Create a fresh context and page for each test
    context = browser.new_context()
    page = context.new_page()
    yield page # Pass the page to test execution

    # Teardown: close context after each test
    context.close()