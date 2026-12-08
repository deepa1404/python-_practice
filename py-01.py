import math

a = 49
print("sqre =",math.sqrt(a))

print("power =",math.pow(2,8))

print("ceil=",math.ceil(5.9))
print("floor =",math.floor(5.4))
print("fact",math.factorial(6))
print("fabs",math.fabs(-5))

import random
a =[3,78,8,45,90]
random.shuffle(a)
print("shuffle =",a)
print("randint",random.randint(3,7))
print("random choice =",random.choice(a))

from datetime import date
today = date.today()
year = today.year
print("year",year)
print("month",today.month)