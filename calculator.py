print("Type a number")
firstnumber = input()
firstnumber = int(firstnumber)
print("Type a second number")
secondnumber = input()
secondnumber = int(secondnumber)
print("addition, subtraction, multiplication or division?")
choice = input()

def addition(x, y):
    return x + y

def subtraction(x, y):
    return x - y

def multiplication(x, y):
    return x * y

def division(x, y):
    return x / y


if choice == "addition":
    result = addition(firstnumber, secondnumber)
    print(result)
elif choice == "subtraction":
    result2 = subtraction(firstnumber, secondnumber)
    print(result2)

elif choice == "multiplication":
    result3 = multiplication(firstnumber, secondnumber)
    print(result3)

elif choice == "division":
    result4 = division(firstnumber, secondnumber)
    print(result4)

result2 = subtraction(firstnumber, secondnumber)
result3 = multiplication(firstnumber, secondnumber)
result4 = division(firstnumber, secondnumber)