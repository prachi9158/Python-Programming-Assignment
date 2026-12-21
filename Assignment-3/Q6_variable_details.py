import sys

value = input("Enter a value: ")

print("Value:", value)
print("Data Type:", type(value))
print("Memory Address:", id(value))
print("Size in Bytes:", sys.getsizeof(value))