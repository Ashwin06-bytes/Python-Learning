'''
 What is Variable?
    Variable is the named memory used to store a data value in a computer memory. 
    e.g. a =10 (a is a variable)
'''
'''
Scope of variable...
    Local -> Enclosed -> Global -> Buildin
    Python variable is dynamic typing(able to understand the data tyoe automatically & overwites for the nest value)
'''
# Variable Scope usecase program

Delivery_partner = "Swiggy"    # Global variable (can use anywhere in the program)

def cart():
    item = "Dosa"   #Enclosed variable(Use within the functions and there childres functions)
    
    def quantity():
        num = 2     #Local variable(use within the functions)
        print(f"I have oredered {num} {item} from {Delivery_partner}.")
    quantity()
cart()

print("Path of the file:", __file__) #Buildin variable

