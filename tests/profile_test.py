from datetime import datetime
import time
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.keys import Keys
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from pages.register_page import RegisterPage
import tests
import tests.test_Register



@pytest.fixture
def browser():
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()

def test_my_profile_page_for_normal_user(browser:webdriver):
    new_account_email=RegisterPage(browser)
    print(new_account_email)
    login_page = LoginPage(browser)
    login_page.open()
    time.sleep(5)
    browser.execute_script('$("#myModal2").modal("show")')
       
    # Enter email and password   
    
    #email="bisma.test@gmail.com"
    #password = "Test123@"
    auto_password="Auto123@"
    login_page.login(new_account_email,auto_password)
    time.sleep(3)

    profile_page=ProfilePage(browser)
    time.sleep(2)
    profile_page.open()
      
    time.sleep(3)
    # Enter profile details
    id_proof="D:\Digitsc\download.jpg"
    address_proof="D:\Digitsc\download.jpg"
    country_name="India"
    state_name="Haryana"
    city_name="Panipat"
    flat_num="56"
    street="ModelTown"
    zipcode="132103"
    nationality="India"
    profile_page.input_details()      
    profile_page.select_place_of_birth(nationality)
    profile_page.upload_files(id_proof,address_proof)
    profile_page.verify_phone_number()
    profile_page.accept_cookies()
    profile_page.location_details(country_name,state_name,city_name,flat_num,street,zipcode)
    profile_page.save_details()
    profile_page.go_to_next_page()
