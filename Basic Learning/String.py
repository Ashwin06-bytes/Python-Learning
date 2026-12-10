'''
What is String ?
    It is the immutable collections of unicode characters that can be used to do operations with text.
'''


text = "Python programmers love writing clean code to solve complex problems"  #String 

# String Operations

print(text)
print(text[0])      # String character can be accessed by the index (in front starting from 0)
print(text[-1])     #(in back starting from -1)
print(text[0:6])    # String Slicing
print(text[:18])
print(text[0:])
print(text[-1:])    

for char in text:
    print(char)

text1 = "python ."
del text1
# print(text1)        # Rises "NameError: name 'text1' is not defined. Did you mean: 'text'?"

s1 = "Python Programming"
print(s1.replace("Python","Java"))