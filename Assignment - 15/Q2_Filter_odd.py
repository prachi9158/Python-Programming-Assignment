#Write a lambda function using filter() which returns a list of even numbers.
Numbers = [1, 2, 3, 4, 5, 6, 7, 8]

Even = list(filter(lambda No: No % 2 == 0, Numbers))

print("Even numbers:", Even)