"""
product_page.py — Handles an individual Shopify product detail page.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class ProductPage(BasePage):
    """
    Represents a Shopify product detail page.
    Handles adding a product to the cart and verifying the action succeeded.
    """

    _ADD_TO_CART_BTN = (By.CSS_SELECTOR, "button[name='add']")

    _CART_COUNT    = (By.CSS_SELECTOR, ".cart-count-bubble span[aria-hidden='true'], "
                                        ".cart-count-bubble span")
    _CART_DRAWER   = (By.CSS_SELECTOR, "cart-drawer, #cart-drawer, .cart-drawer")
    _SUCCESS_TOAST = (By.XPATH,
                      "//*[contains(@class,'toast') or contains(@class,'success') "
                      "or contains(@class,'added')]")

    def add_to_cart(self) -> None:
        """Click the Add to Cart button."""
        btn = self.wait.until(
            EC.element_to_be_clickable(self._ADD_TO_CART_BTN)
        )
        btn.click()

    def is_product_added(self) -> bool:
        """
        Return True when any confirmation signal is detected:
          - cart count badge shows a number, OR
          - a cart drawer becomes visible, OR
          - a success / 'added' toast appears.
        """
        try:
            self.wait.until(
                EC.any_of(
                    EC.visibility_of_element_located(self._CART_COUNT),
                    EC.visibility_of_element_located(self._CART_DRAWER),
                    EC.visibility_of_element_located(self._SUCCESS_TOAST),
                )
            )
            return True
        except Exception:
            return False

    def get_cart_count(self) -> int:
        """Return the numeric value shown on the cart badge (0 if not visible)."""
        try:
            badge = self.driver.find_element(*self._CART_COUNT)
            return int(badge.text.strip()) if badge.text.strip().isdigit() else 0
        except Exception:
            return 0
