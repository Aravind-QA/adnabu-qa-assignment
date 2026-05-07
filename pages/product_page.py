from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class ProductPage(BasePage):
    ADD_TO_CART_BUTTON = (
        By.CSS_SELECTOR,
        "button[name='add'], button[type='submit'][name='add'], form[action*='/cart/add'] button[type='submit']",
    )
    ADD_TO_CART_FORM = (By.CSS_SELECTOR, "form[action*='/cart/add'][data-type='add-to-cart-form']")

    def add_to_cart(self):
        add_button = self.clickable(self.ADD_TO_CART_BUTTON)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", add_button)

        form = self.visible(self.ADD_TO_CART_FORM)
        self.driver.execute_script("HTMLFormElement.prototype.submit.call(arguments[0]);", form)
        self.wait.until(EC.url_contains("/cart"))
