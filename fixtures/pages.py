from pages.home import HomePage
from pages.browse import BrowsePage
from pages.streaming import StreamingPage

import pytest

@pytest.fixture
def home_page(driver, platform):
    return HomePage(driver, platform)

@pytest.fixture
def browse_page(driver, platform):
    return BrowsePage(driver, platform)

@pytest.fixture
def streaming_page(driver, platform):
    return StreamingPage(driver, platform)