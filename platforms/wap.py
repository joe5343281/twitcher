from locators.wap.home import HomeLocator
from locators.wap.browse import BrowseLocator
from locators.wap.steaming import StreamingLocator


class WapPlatform:
    WIDTH = 375
    HEIGHT = 667

    HOME_LOCATOR = HomeLocator
    BROWSE_LOCATOR = BrowseLocator
    STREAMING_LOCATOR = StreamingLocator
    BASE_URL = "https://www.twitch.tv/"

    @classmethod
    def apply_browser_options(cls, options):
        mobile_emulation = {
            "deviceName": "iPhone SE"
        }

        options.add_argument("--lang=en-US")
        options.add_argument(
            f"--window-size={cls.WIDTH},{cls.HEIGHT}"
        )
        options.add_experimental_option(
            "mobileEmulation",
            mobile_emulation
        )

        return options
