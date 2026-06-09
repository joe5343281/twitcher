from selenium.webdriver.common.by import By

class HomeLocator:
    browse_tab = (By.XPATH, "//a[@href='/directory']/div[.//div[text()='Browse']]")
