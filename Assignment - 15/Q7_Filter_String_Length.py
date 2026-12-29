#Write a lambda function using filter() which returns strings having length greater than 5.

Names = ["Prachi", "Ram", "Python", "Amit", "Marvellous"]

Result = list(filter(lambda Name: len(Name) > 5, Names))

print("Strings:", Result)