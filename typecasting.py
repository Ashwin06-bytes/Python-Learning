'''
What is typecasing?
    converting one data type to another datatype.
What is the use of the typecasting?
    > input from console is always a string to to conver onto the required datatype for the mathematical operations.
    > while reading the data from the file we need to convert specific coloums to its orginal datatype.
'''
a = "10"
b = 10.123
name = "Ashwin"

print(type(a))
print(type(b))
print(type(name))

print(type(int(a)))
print(type(int(b)))
#print(type(int(name)))  > all string values cant able to cast into another type.