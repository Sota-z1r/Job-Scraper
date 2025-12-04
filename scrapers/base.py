# webスクレイパーのベース

class BaseScraper:
    media_name = ""

    def __init__(self, driver=None):
        self.driver = driver  # Selenium/Playwright ドライバを保持可能

    def build_url(self, *args, **kwargs):
        raise NotImplementedError

    def scrape_page(self, url, *args, **kwargs):
        raise NotImplementedError

    def run(self, conditions):
        """
        共通処理（ページループなど）はここで書ける
        """
        all_data = []
        return all_data
