"""
password_page.py — Handles the Shopify store-password protection page.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class PasswordPage(BasePage):
    """
    Shopify renders a password gate before the storefront when the store is
    password-protected. This page object unlocks it.
    """

    _PASSWORD_INPUT = (By.ID, "password")
    _SUBMIT_BUTTON  = (By.CSS_SELECTOR, "button[type='submit']")

    def unlock(self, password: str) -> None:
        """Type the store password and submit the form."""
        pwd_field = self.wait.until(
            EC.visibility_of_element_located(self._PASSWORD_INPUT)
        )
        pwd_field.clear()
        pwd_field.send_keys(password)
        self.wait.until(
            EC.element_to_be_clickable(self._SUBMIT_BUTTON)
        ).click()
