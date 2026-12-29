#Write a lambda function using reduce() which returns product of all elements.

from functools import reduce

Numbers = [1, 2, 3, 4, 5]

Product = reduce(lambda No1, No2: No1 * No2, Numbers)

print("Product:", Product)