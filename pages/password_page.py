from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class PasswordPage(BasePage):
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password'], input[name='password']")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit'], input[type='submit']")

    def unlock_if_required(self, password):
        if not self.is_present(self.PASSWORD_INPUT):
            return

        password_input = self.visible(self.PASSWORD_INPUT)
        password_input.send_keys(password)
        self.clickable(self.SUBMIT_BUTTON).click()
        self.wait.until(EC.staleness_of(password_input))
