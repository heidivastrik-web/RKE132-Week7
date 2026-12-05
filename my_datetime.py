import datetime

now = datetime.datetime.now()

print(now.year) #kuvab aasta
print(now.month) #kuvab kuu
print(now.day) #kuvab kuupäeva
print(now.hour) #kuvab tunnid

weekday = now.strftime("%a")
print(weekday)