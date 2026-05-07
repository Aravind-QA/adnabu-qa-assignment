from urllib.parse import quote_plus, urljoin

from pages.base_page import BasePage


class HomePage(BasePage):
    def search_for(self, base_url, query):
        search_url = urljoin(base_url.rstrip("/") + "/", f"search?q={quote_plus(query.strip())}")
        self.open(search_url)

