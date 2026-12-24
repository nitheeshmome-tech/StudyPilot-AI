import math 
import random


sub = ["Pyhton","Java","C++"]
num = [1,2,3,4,5]
print(math.sqrt(144))
print(random.randint(1,100))
print(random.choice(sub))
print(random.shuffle(num))

print("\n  date and time modules")
# date time
import datetime
now = datetime.datetime.now()
print(now)

tdy = datetime.date.today()
print(tdy)

print(tdy.year)
print(tdy.month)
print(tdy.day)