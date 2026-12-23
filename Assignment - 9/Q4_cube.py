#Accept one number and print the cube of that number.

def Cube(num):
    result = num * num * num
    print("Cube =", result)

n = int(input("Enter a number: "))
Cube(n)