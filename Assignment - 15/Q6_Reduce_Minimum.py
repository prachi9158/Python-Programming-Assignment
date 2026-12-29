#Write a lambda function using reduce() which returns minimum element.
from functools import reduce

Numbers = [10, 25, 5, 40, 15]

Minimum = reduce(lambda No1, No2: No1 if No1 < No2 else No2, Numbers)

print("Minimum:", Minimum)