#Create a function ChkGreater() that accepts two numbers and prints the greater number.

def ChkGreater(num1, num2):
    if num1 > num2:
        print(num1, "is greater")
    elif num2 > num1:
        print(num2, "is greater")
    else:
        print("Both numbers are equal")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

ChkGreater(a, b)