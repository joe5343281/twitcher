from actions.bot import ActionBot
from selenium.webdriver.remote.webdriver import WebDriver

class BasePage:

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.action = ActionBot(driver)

    def scroll_down(self, delta_y):
        self.action.scroll_by(delta_y)

    def screen_shot(self):
        self.driver.save_screenshot("streamming.png")
