"""
conftest.py — Pytest fixtures for AdNabu QA automation.
"""

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture(scope="function")
def driver():
    """
    Set up a Chrome WebDriver instance before each test and tear it down after.
    Uses webdriver-manager to automatically handle ChromeDriver installation.
    """
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")
    # Uncomment the line below to run tests headlessly (no browser window):
    # options.add_argument("--headless=new")

    chrome_driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options,
    )
    yield chrome_driver
    chrome_driver.quit()
