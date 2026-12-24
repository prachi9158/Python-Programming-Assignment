#Write a program which accepts one character and checks whether it is vowel or consonant.

ch = input("Enter a character: ")

if ch in "aeiouAEIOU":
    print("Vowel")
else:
    print("Consonant")