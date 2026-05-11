"""
test_add_to_cart.py
===================
Automated test: Search for a product and add it to the cart successfully.

Store  : AdNabu Test Store  (https://adnabu-store-assignment1.myshopify.com)
Tool   : Python + Selenium (pytest)
Author : QA Candidate
"""

import pytest
from pages.password_page import PasswordPage
from pages.search_results_page import SearchResultsPage
from pages.product_page import ProductPage

BASE_URL       = "https://adnabu-store-assignment1.myshopify.com"
STORE_PASSWORD = "AdNabuQA"
SEARCH_QUERY   = "board"
TARGET_PRODUCT = "The Complete Snowboard"


def build_search_url(base: str, query: str) -> str:
    return f"{base}/search?q={query}&type=product"


def test_search_and_add_to_cart(driver):
    """
    Scenario : Search for a product and add it to the cart successfully.

    Steps
    -----
    1. Open the store URL and unlock the password-protected storefront.
    2. Navigate to the search-results page.
    3. Scroll down and click the target product.
    4. Click Add to Cart.
    5. Assert that the cart reflects the newly added item.
    """

    # Step 1: Open store and enter password
    driver.get(BASE_URL)
    PasswordPage(driver).unlock(STORE_PASSWORD)

    # Step 2: Navigate to search results
    driver.get(build_search_url(BASE_URL, SEARCH_QUERY))

    # Step 3: Scroll and click the target product
    results_page = SearchResultsPage(driver)
    product_name = results_page.scroll_and_click_product_by_name(TARGET_PRODUCT)
    print(f"\n  -> Opened product : '{product_name}'")

    # Step 4: Add to cart
    product_page = ProductPage(driver)
    product_page.add_to_cart()

    # Step 5: Verify cart was updated
    assert product_page.is_product_added(), (
        f"Add-to-cart confirmation was NOT detected after clicking "
        f"'Add to Cart' for '{product_name}'. "
        "Check that the product is available and not sold out."
    )
    print(f"  -> '{product_name}' successfully added to the cart [PASS]")
