#Write a lambda function using filter() which returns count of even numbers.

Numbers = [1, 2, 3, 4, 5, 6, 7, 8]

Even = list(filter(lambda No: No % 2 == 0, Numbers))

Count = len(Even)

print("Count of even numbers:", Count)