from pages.base_page import BasePage
from platforms.wap import StreamingLocator

import time

class StreamingPage(BasePage):

    def __init__(self, driver, platform):
        super().__init__(driver)
        self.platform = platform
        self.locator: StreamingLocator = platform.STREAMING_LOCATOR

    def wait_streaming_loaded(self):
        self.action.wait_element_loaded(self.locator.video_player)
        time.sleep(3)