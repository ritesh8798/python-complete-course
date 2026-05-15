import datetime

x = datetime.datetime.now()
print(x)

year = x.strftime("%Y")
month = x.strftime("%B")
hour = x.strftime("%H")
AM_PM = x.strftime("%p")
minute = x.strftime("%M")
print(year)
print(month)
print(hour)
print(AM_PM)
print(minute)