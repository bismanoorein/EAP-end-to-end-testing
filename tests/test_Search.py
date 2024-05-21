


import time
import pytest
from  selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.search_property_page import Search
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


def test_click_signin_button():
   driver= webdriver.Chrome()
   driver.maximize_window()
   #driver.get("https://test.estateagentpower.com/")
   driver.get("http://local.estateagentpower.com/")
   time.sleep(5)
   driver.execute_script('$("#myModal2").modal("show")')
   assert driver.find_element(By.ID, "email_login")
   
  

def test_search_property_in_london(browser: webdriver):
   search_in_london=Search(browser)
   search_in_london.open()
   city_name="London"
   search_in_london.search_city(city_name)
    # Wait for the total homes element to be visible
   total_homes = WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//span[@id='tatal_homes']"))
    )
    
    # Extract the text of the total homes element
   total_homes_text = total_homes.text
    
    # Print the total number of homes displayed
   print("The total number of homes displayed:", total_homes_text)
    
    # Assert that the total homes element is displayed
   assert total_homes.is_displayed()
  