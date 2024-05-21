from datetime import datetime
import time
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.keys import Keys
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.add_property import AddPropertyPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage




@pytest.fixture
def browser():
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()

def test_add_property_residential(browser:webdriver):
    login_page = LoginPage(browser)
    login_page.open()
    time.sleep(5)
    browser.execute_script('$("#myModal2").modal("show")')
       
    # Enter email and password        
    email="bisma.test@gmail.com"
    password = "Test123@"
    login_page.login(email, password)
    time.sleep(5)    

    add_prop_residential= AddPropertyPage(browser)
    add_prop_residential.open()   

    time.sleep(5)

    add_prop_residential.accept_cookies()
    time.sleep(2)

    add_prop_residential.prop_type()

    country_name="India" 
    state_name="Haryana"
    city_name="Panipat"
    flat_num="56"
    street="ModelTown"
    zipcode="132103"
    profile_page=ProfilePage(browser)

    # Location Tab
    profile_page.location_details(country_name,state_name,city_name,flat_num,street,zipcode)
    time.sleep(3) 

     # navigate to Description Tab
    add_prop_residential.save_and_next()
    time.sleep(5)
    add_prop_residential.name_title_of_property()
    time.sleep(2)
    add_prop_residential.add_description_tab_details()
    time.sleep(3)    

    # navigate to Listing Tab
    add_prop_residential.navigate_to_listing()
    time.sleep(3) 
    add_prop_residential.listing_tab()

    #navigate to media tab
    add_prop_residential.navigate_to_media()
    time.sleep(3)
    add_prop_residential.media_tab()
    add_prop_residential.check_media_or_doc()
    add_prop_residential.assert_image()
    time.sleep(5)

    #navigate to amenities tab
    add_prop_residential.navigate_to_amenities()
    time.sleep(3)
    add_prop_residential.amenities_tab()
    time.sleep(3)

    #navigate to docs tab
    add_prop_residential.navigate_to_docs()
    time.sleep(3)
    add_prop_residential.docs_tab_land()
    add_prop_residential.check_media_or_doc()
    add_prop_residential.assert_image()
    time.sleep(5)
    
    add_prop_residential.docs_tab_env()
    add_prop_residential.check_media_or_doc()
    add_prop_residential.assert_image()
    time.sleep(5)
    add_prop_residential.docs_tab_local()
    add_prop_residential.check_media_or_doc()
    add_prop_residential.assert_image()
    time.sleep(5)
    add_prop_residential.navigate_to_package()
    time.sleep(3)
    add_prop_residential.package_tab()
    time.sleep(2)
    add_prop_residential.navigate_to_preview()
    time.sleep(5)
    add_prop_residential.assert_preview_page()
    

       