from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class SearchResultsPage(BasePage):
    PRODUCT_LINKS = (
        By.CSS_SELECTOR,
        "a[href*='/products/'], .product-card a, .card__heading a, .grid-product__link",
    )

    def open_first_product(self):
        self.wait.until(EC.presence_of_all_elements_located(self.PRODUCT_LINKS))

        for product in self.driver.find_elements(*self.PRODUCT_LINKS):
            if product.is_displayed() and product.is_enabled():
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", product)
                product.click()
                return

        raise AssertionError("No clickable product was found in the search results.")
