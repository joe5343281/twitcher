from pages.home import HomePage
from pages.browse import BrowsePage
from pages.streaming import StreamingPage

import pytest

class TestWapStreamerPage:

    @pytest.mark.parametrize("platform", ["wap"], indirect=True)
    def test_streamer_page_is_loaded_on_wap(self,
                                            home_page: HomePage,
                                            browse_page: BrowsePage,
                                            streaming_page: StreamingPage):
        #Step 1: Go to twitch
        home_page.open()

        #Step 2: Click in the search icon
        home_page.goto_browse()
        browse_page.click_search_bar()

        #Step 3: Input StarCraft II
        browse_page.input_search_bar("StarCraft II")

        #Step 4: Scroll down 2 times
        browse_page.scroll_down(200)
        browse_page.scroll_down(200)
        browse_page.click_game(0)

        #Step 5: Select one streamer
        browse_page.click_streamer(0)

        #Step 6: On the streamer page wait until all is load and take a screenshot
        streaming_page.wait_streaming_loaded()
        streaming_page.screen_shot()
