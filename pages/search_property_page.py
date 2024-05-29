from selenium.webdriver.common.by import By

class Search:
    def __init__(self, driver):
        self.driver = driver
        #self.url = "https://test.estateagentpower.com/"
        self.url = "http://estateagentpower.test"
                    

        # Locators
        self.search_box = (By.ID, "search_city")
        self.search_icon = (By.ID, "search_button")

    def open(self):
        self.driver.get(self.url)

    def search_city(self, city):
        #self.driver.find_element(*self.search_box).send_keys(search_box)
        self.driver.find_element(*self.search_box).send_keys(city)
        self.driver.find_element(*self.search_icon).click()

    def retrieve_no_property_message(self):
        return self.retrieve_element_text()

