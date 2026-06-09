from selenium.webdriver.common.by import By

class BrowseLocator:
    search_bar = (By.XPATH, "//input")
    game = (By.XPATH, "//ul/li[.//img]")
    streamer = (By.XPATH, "//article/button")
    thumbnail = (By.XPATH, "//article//img")
