#Write a lambda function using reduce() which returns addition of all elements.
from functools import reduce

Numbers = [1, 2, 3, 4, 5]

Addition = reduce(lambda No1, No2: No1 + No2, Numbers)

print("Addition:", Addition)