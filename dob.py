from datetime import datetime


dt=datetime.now()
print(dt)
current_minutes = dt.minute
print(current_minutes)


dob = dt.replace(year=dt.year - 20)   
format_date=datetime.date.strftime(dob,"%d%m%Y")
