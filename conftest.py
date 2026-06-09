import pytest

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from platforms.desktop import DesktopPlatform
from platforms.wap import WapPlatform
from fixtures.pages import *

def pytest_addoption(parser):
    parser.addoption(
        "--platform",
        action="store",
        default=None,
        choices=["desktop", "wap"],
        help="Choose platform: desktop or wap"
    )

@pytest.fixture
def platform(request):
    mapping = {
        "desktop": DesktopPlatform,
        "wap": WapPlatform,
    }

    return mapping[request.param]


@pytest.fixture
def driver(platform):
    options = webdriver.ChromeOptions()
    options = platform.apply_browser_options(options)

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    yield driver
    driver.quit()
