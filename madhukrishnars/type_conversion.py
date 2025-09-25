#use a tuple when the data should not be changed.
my_list=[1,2,3,4]
my_tuple=tuple(my_list)
print(my_tuple)
print(type(my_tuple))

#use a list when you need to modify the elements later
my_tuple=(5,6,7)
my_list=list(my_tuple)
print(my_list)
print(type(my_list))

#use a set when only unique values are needed
my_list=[1,2,2,3,3,4]
my_set=set(my_list)
print(my_set)
print(type(my_set))


#when you want to apply indexing or preserve order(after converting to list)
my_set={10,20,30}
my_list=list(my_set)
print(my_list)
print(type(my_list))

#dictionary to list of keys
student={'name':'madhu','age':19,'grade':'A'}
key_list = list(student.keys())
print(key_list)

#dictionary to list of values
student={'name':'madhu','age':19,'grade':'A'}
value_list=list(student.values())
print(value_list)

#dictionary to list of items
student={'name':'madhu','age':19}
items_list=list(student.items())
print(items_list)
