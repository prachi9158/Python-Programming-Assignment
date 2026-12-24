#Write a program which accepts one number and prints binary equivalent.

num = int(input("Enter a number: "))

binary = bin(num)

print("Binary Equivalent:", binary[2:])