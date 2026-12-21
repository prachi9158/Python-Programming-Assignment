lst = [10, 20, 30]
tpl = (10, 20, 30)

lst[0] = 100
tpl[0] = 100



#TypeError: 'tuple' object does not support item assignment


#Explanation:
#A list is mutable, so its elements can be modified.
#A tuple is immutable, so we cannot change its elements after creation.



