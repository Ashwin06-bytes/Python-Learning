'''
Arithematic operator => +, -, *, /, %, //(floor division, returns whole number of quitient.)
Logical operator     => and (all true), or (one true), not (compliment)
Comparator operator  => < , > , ==
Assignment operator  => +=, -=, *=, ...
'''
#Example Program

amount = 1200
tax = 0.18
total = amount + (amount * tax)     #Arithematic operator
print(total)

if total > 1000 :
    discount = 0.20
    total -= discount
    print(total)

'''
#Example 2

age = 60
student = "Yes"

if age > 60 or student == Yes:    # Logical & Comparator
    print(Discount applied)
    
'''