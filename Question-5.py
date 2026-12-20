import re
a=input()
b=r'^[a-z@a-z]+$'
if re.match(b,a):
    print("Found a match!")
else:
    print("Not matched!")
