'''
there are two methods to get input in py.
    1. input() #function (used when get input while running)
    2. sys.argv #list of command-line arguments
'''
# a = int(input("enter the value:"))  method 1

import sys  #method 2

if len(sys.argv) != 3:
    print("Usage: python input_handling.py <full_name> <last_name>")
    sys.exit(1)

full_name = sys.argv[1]
last_name = sys.argv[2]
#full_name = sys.argv[1:]  (can give like this if we can know the number of argv in input)

email = f"{full_name.lower().replace(' ', '.')}.{last_name.lower()}@company.com"
print(email)