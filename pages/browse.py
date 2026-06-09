from pages.base_page import BasePage
from platforms.wap import BrowseLocator

class BrowsePage(BasePage):

    def __init__(self, driver, platform):
        super().__init__(driver)
        self.platform = platform
        self.locator: BrowseLocator = platform.BROWSE_LOCATOR

    def click_search_bar(self):
        self.action.click(self.locator.search_bar)

    def input_search_bar(self, text):
        self.action.input_text(self.locator.search_bar, text)

    def click_game(self, idx):
        self.action.wait_element_loaded(self.locator.game)
        elements = self.driver.find_elements(*self.locator.game)
        elements[idx].click()

    def click_streamer(self, idx):
        self.action.wait_element_loaded(self.locator.thumbnail)
        elements = self.driver.find_elements(*self.locator.streamer)
        self.action.hover(elements[idx])
        elements[idx].click()
