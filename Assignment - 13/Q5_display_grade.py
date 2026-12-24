#Write a program which accepts marks and displays grade.
#Conditions:
#Marks greater than or equal to 75 – Distinction
#Marks greater than 60 – First Class
#Marks greater than or equal to 50 – Second Class
#Marks below 50 – Fail


marks = int(input("Enter your marks: "))

if marks >= 75:
    print("Distinction")
elif marks > 60:
    print("First Class")
elif marks >= 50:
    print("Second Class")
else:
    print("Fail")