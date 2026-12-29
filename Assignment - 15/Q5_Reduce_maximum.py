#Write a lambda function using reduce() which returns maximum element.
from functools import reduce

Numbers = [10, 25, 5, 40, 15]

Maximum = reduce(lambda No1, No2: No1 if No1 > No2 else No2, Numbers)

print("Maximum:", Maximum)