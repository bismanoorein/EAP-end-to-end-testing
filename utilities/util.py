import datetime
import json
import random
import autoit
from selenium.webdriver.common.action_chains import ActionChains 
from selenium.common.exceptions import NoSuchElementException
import time
from selenium.webdriver.support.ui import Select

def generate_random_phone_number():
    first_digit = str(random.randint(7, 9)) 
    rest_of_number = str(random.randint(100000000, 999999999)).zfill(9)
    phone_number = first_digit + rest_of_number
    phone_number="+91"+phone_number
    return phone_number

def create_dob():
    dt=datetime.datetime.now()
    print(dt)
    current_minutes = dt.minute
    print(current_minutes)
    dob=datetime.date.today()
    dob = dob.replace(year=dt.year - 20)   
    format_date=datetime.date.strftime(dob,"%d%m%Y")
    return format_date

def generate_email_with_time_stamp():
     time_stamp = datetime.datetime.now().strftime("%Y_%m_%d_%H_%M_%S")
     
     return "bisma.test+"+time_stamp+"@gmail.com"


def availability_date():
    dt=datetime.datetime.now()
    format_date= datetime.date.strftime(dt,"%d%m%Y")    
    # Get the current date and time with timezone information
    current_time = datetime.now(datetime.timezone.utc)    
    return format_date,current_time


def upload_files(path): 
    
    handle = "[CLASS:#32770; TITLE:Open]"
    autoit.win_wait(handle, 100)
    time.sleep(5)
    autoit.control_set_text(handle, "Edit1",path )
    time.sleep(5)
    autoit.control_click(handle, "Button1")
    time.sleep(10)

def select_method(drop_down,option):
        try:
               country_dropdown = Select(drop_down)
               time.sleep(3)
               country_dropdown.select_by_visible_text(option)
        except NoSuchElementException:
               print("")


        
                      