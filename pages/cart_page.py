from urllib.parse import urljoin

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEMS = (
        By.CSS_SELECTOR,
        ".cart-item, .cart__row, [data-cart-item], tr.cart-item, cart-items:not(.is-empty), form[action='/cart'] [href*='/products/']",
    )

    def open_cart(self, base_url):
        self.open(urljoin(base_url.rstrip("/") + "/", "cart"))

    def has_items(self):
        return len(self.elements(self.CART_ITEMS)) > 0
