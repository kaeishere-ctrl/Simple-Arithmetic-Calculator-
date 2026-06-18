X = input ("Enter the firstnumber: ")
operator = input ("Enter an operator: ")
y = input ("Enter the second nunmber: ")

if operator == "+":
    print (X, "+", y, "=", int(X) + int(y))

elif operator == "-":
    print (X, "-", y,  "=", int(X) -int(y))

elif operator =="*":
    print (X, "*", y, "=", int(X) * int(y))

else:
    print("Error found")
    