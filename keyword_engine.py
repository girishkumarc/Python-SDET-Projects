from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class KeywordEngine(BasePage):
    """Runs steps written as data: keyword, locator type, locator, value."""

    LOCATORS = {"id": By.ID, "css": By.CSS_SELECTOR, "xpath": By.XPATH, "class": By.CLASS_NAME}

    def execute(self, step):
        keyword = step["keyword"]
        locator = (self.LOCATORS[step["by"]], step["locator"])

        if keyword == "enter":
            self.enter_text(locator, step["value"])
        elif keyword == "click":
            self.click(locator)
        elif keyword == "verify_text":
            actual = self.get_text(locator)
            assert actual == step["value"], f"Expected {step['value']!r}, got {actual!r}"
        else:
            raise ValueError(f"Unknown keyword: {keyword}")

    def run(self, steps):
        for step in steps:
            self.execute(step)
