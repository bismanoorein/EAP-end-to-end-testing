import datetime
import json
import random
import string
import autoit
from selenium.webdriver.common.action_chains import ActionChains 
from selenium.common.exceptions import NoSuchElementException
import time
from selenium.webdriver.support.ui import Select
import requests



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
    format_date=datetime.date.strftime(dob,"%d-%m-%Y")
    return format_date

def generate_email_with_time_stamp():
     time_stamp = datetime.datetime.now().strftime("%Y_%m_%d_%H_%M_%S")     
     return "bisma.test+"+time_stamp+"@gmail.com"


def availability_date():
    dt=datetime.datetime.now()
    format_date= datetime.date.strftime(dt,"%d-%m-%Y")    
    # Get the current date and time with timezone information
    current_time = datetime.datetime.now(datetime.timezone.utc)   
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


def generate_password(length=8):
    if length < 4:
        raise ValueError("Password length must be at least 4 to include all character types.")

    # Ensuring at least one of each required character type
    upper = random.choice(string.ascii_uppercase)
    lower = random.choice(string.ascii_lowercase)
    digit = random.choice(string.digits)
    special = random.choice(string.punctuation)

    # Filling the rest of the password length with random characters
    remaining = random.choices(string.ascii_letters, k=length - 4)
    
    # Combining all characters and shuffling to avoid predictable patterns
    password_list = list(upper + lower + digit + special + ''.join(remaining))
    random.shuffle(password_list)
    return ''.join(password_list)

    # Generate the password
print(generate_password(8))

