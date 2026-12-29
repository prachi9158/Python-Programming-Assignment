#Write a lambda function using filter() which returns numbers divisible by both 3 and 5.

Numbers = [10, 15, 20, 30, 45, 50, 60]

Result = list(filter(lambda No: No % 3 == 0 and No % 5 == 0, Numbers))

print("Numbers:", Result)