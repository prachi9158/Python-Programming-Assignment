#predict the output and explain why this happens.

a=10
b=10

print (id(a),id(b))

#Explanation
#Both IDs are same

#Both variables a and b have the same integer value 10.
# Python commonly reuses the same object for small integers.
# Therefore, both variables can have the same ID.