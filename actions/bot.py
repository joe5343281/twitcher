from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains

class ActionBot:
    
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def click(self, locator):
        self.wait_element_loaded(locator)
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    def input_text(self, locator, text):
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        element.send_keys(text)

    def get_text(self, locator):
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        return element.text
    
    def clear_text(self, locator):
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        element.clear()

    def hover(self, element):
        ActionChains(self.driver) \
            .move_to_element(element) \
            .perform()

    def wait_element_loaded(self, locator):
        self.wait.until(
            EC.visibility_of_element_located(locator)
        )
 
    def _is_page_ready(self, driver):
        return (
            driver.execute_script(
                "return document.readyState"
            ) == "complete"
        )

    def wait_page_ready(self):
        self.wait.until(self._is_page_ready)

    def scroll_by(self, x=0, y=500):
        self.driver.execute_script(
            "window.scrollBy(arguments[0], arguments[1]);",
            x,
            y
        )