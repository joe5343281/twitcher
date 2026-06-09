from pages.base_page import BasePage
from platforms.wap import HomeLocator

class HomePage(BasePage):

    def __init__(self, driver, platform):
        super().__init__(driver)
        self.platform = platform
        self.locator: HomeLocator = platform.HOME_LOCATOR

    def open(self):
        self.driver.get(self.platform.BASE_URL)

    def goto_browse(self):
        self.action.wait_element_loaded(self.locator.browse_tab)
        self.action.click(self.locator.browse_tab)
