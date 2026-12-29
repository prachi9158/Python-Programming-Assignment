#Write a lambda function using filter() which returns a list of odd numbers.
Numbers = [1, 2, 3, 4, 5, 6, 7, 8]

Odd = list(filter(lambda No: No % 2 != 0, Numbers))

print("Odd numbers:", Odd)