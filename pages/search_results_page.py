"""
search_results_page.py — Handles the /search results page.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException

from pages.base_page import BasePage


class SearchResultsPage(BasePage):
    """
    Represents the search-results page returned by Shopify's native search.
    Works with the Dawn theme and most standard Shopify themes.
    """

    _PRODUCT_LINK_SELECTORS = [
        ".card__heading a",
        ".product-item__title a",
        "h3.card__heading a",
        ".grid-item__title a",
        "[class*='product-card'] a[href*='/products/']",
    ]

    def scroll_and_click_product_by_name(self, product_name: str) -> str:
        """
        Wait for results to load, scroll to the product matching `product_name`,
        and click it. Falls back to a JavaScript click if the element is
        intercepted by an overlay. Returns the matched product name.
        """
        self._wait_for_results()

        for selector in self._PRODUCT_LINK_SELECTORS:
            elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
            for element in elements:
                if product_name.lower() in element.text.strip().lower():
                    self.driver.execute_script(
                        "arguments[0].scrollIntoView({block: 'center'});", element
                    )
                    name = element.text.strip() or product_name
                    try:
                        self.wait.until(EC.element_to_be_clickable(element)).click()
                    except ElementClickInterceptedException:
                        self.driver.execute_script("arguments[0].click();", element)
                    return name

        raise RuntimeError(
            f"Could not find '{product_name}' on the search results page. "
            "Verify the search query returns results and check your selectors."
        )

    def _wait_for_results(self) -> None:
        """Wait until at least one product link is present on the page."""
        for selector in self._PRODUCT_LINK_SELECTORS:
            try:
                self.wait.until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                )
                return
            except Exception:
                continue
        raise RuntimeError("Search results page did not load any product links.")
