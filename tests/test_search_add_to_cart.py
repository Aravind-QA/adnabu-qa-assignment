from pages.cart_page import CartPage
from pages.home_page import HomePage
from pages.password_page import PasswordPage
from pages.product_page import ProductPage
from pages.search_results_page import SearchResultsPage


def test_search_product_and_add_to_cart_successfully(driver, config):
    base_url = config["store_url"]

    PasswordPage(driver).open(base_url)
    PasswordPage(driver).unlock_if_required(config["store_password"])

    HomePage(driver).search_for(base_url, config["product_query"])
    SearchResultsPage(driver).open_first_product()
    ProductPage(driver).add_to_cart()

    cart_page = CartPage(driver)
    cart_page.open_cart(base_url)

    assert cart_page.has_items(), "Expected at least one product to be present in the cart."
