from datetime import datetime
import datetime

dt=datetime.datetime.now()
print(dt)
current_minutes = dt.minute
print(current_minutes)
dob=datetime.date.today()

dob = dob.replace(year=dt.year - 20)   
format_date=datetime.date.strftime(dob,"%d%m%Y")

def convert_to_words(num):  
   ONES = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]  
   TEENS = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]   
   TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]  

   if num == 0:  
        return "zero"  
   elif num< 10:  
        return ONES[num]  
   elif num< 20:  
        return TEENS[num - 10]  
   elif num< 100:  
        return TENS[num // 10] + (" " + convert_to_words(num % 10) if num % 10 != 0 else "")  


minute_name = convert_to_words(current_minutes)  
print(minute_name)   
'''
from selenium.common.exceptions import WebDriverException

try:
     driver.execute_script("alert('Welcome to EAP');")
     except WebDriverException:
      pass
    driver.switch_to.alert.text # output is "Welcome to EAP"
    driver.switch_to.alert.accept() # alert closed   '''