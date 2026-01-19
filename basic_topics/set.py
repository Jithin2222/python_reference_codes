

# set - used for unique access, removing duplicate entries, 3 ways we can create a set

# name_set = {'akash','emilia','trony','kevin','lisy','akash','emile'}
# print(name_set)

# #using constructor
# s2 = set(['james','lisy','kevin','nivin'])
# print(s2)

# s3=set('helloo')
# print(s3)

# without built in 
# write a program to reverse the element in a list
# find the largest and smallest element in a list 
# write a program to find out the duplicate element in a list and the duplicate should be printed


'''

# question no : 1 - write a program to reverse the element in a list

num_list = [10, 15, 20, 25, 30, 35, 40, 45, 50]
reversed_list = num_list[::-1]
print(f"The reversed list of elements are : {reversed_list}")

# - to find the largest and smallest elements

reversed_list = num_list[::-1]
lg_num = num_list[0]  # setting a var largest to the first element of the list (guessing)
sm_num = num_list[0]  # setting a var smallest to the first element 
for i in num_list:
    if i > lg_num:    
        lg_num = i    
    elif i < sm_num:  
        sm_num = i
print(f"the largest element in the provided list is : {lg_num}")
print(f"The smallest number in the provided list is : {sm_num}")

# write a program to find and print duplicate element in the list

dup_list = [1,2,3,3,4,4,5,66,6,33,22,1,2,3,33]

duplicates = []
check = []  # empty list to track the numbers already seen

for number in dup_list:
    if number in check:
        if number not in duplicates:
            duplicates.append(number)
    else:
        check.append(number)
print(f"The duplicate element in the list are : {duplicates}")

# question - write a program to take tuple and count of each element

inp = tuple(input("Enter the elements : ").split())
for num in inp:
    count=0
    for i in inp:
        if i == num:
            count += 1
print(f"the element {num} repeated {count} times")

'''

# to create a set - for student management -
# student a -  maths, science, english
# student b - english , history, science
# student c - biology, chemistry


student_a = {'maths', 'science', 'english', 'english'}
student_b = {'english', 'history', 'science'}
student_c = {'biology', 'chemistry'}
print(student_a)
print(student_b)
print(student_c)

student_c.add("hindi")
print(student_c)
student_c.update(['abc','def'])
print(student_c)

student_b.update(student_c)
print(student_b)

student_b.remove('abc') # using remove if the element is not present it will throw an error
print(student_b)

student_b.discard('xyz')  # using discard it will not throw an error
print(student_b)

popped_student = student_b.pop()
print(popped_student)

print(student_a | student_b)
print(student_a.union(student_b))

print(student_b & student_a)
print(student_b.intersection(student_a))

print("A-->",student_a)
print("B-->",student_b)

print(student_a-student_b)
print(student_a.difference(student_b))

a={1,2,3}
b={1,2,3,4,5,6}
print(a.issubset(b))
print(b.issubset(a))

print(a.issuperset(b))
print(b.issuperset(a))

A = {1,2}
B = {3,4}
C = {2,3}
print(A.isdisjoint(B))  # no common
print(A.isdisjoint(C))  # 2 is common

# frozen set

fs1 = frozenset({1,2,3,4,3,4,5})
fs2 = frozenset((1,2,3,3,4,5,6,6,4))
print(fs1)
print(fs2)
print(fs1.union(fs2))

# frozen set are immutable while set are mutable
# frozen set - frozenset() - syntax

#A frozenset in Python is an immutable version of a standard set. Like sets, frozenset objects store an unordered collection of unique elements. The key distinction is that once a frozenset is created, its elements cannot be added, removed, or modified.
# Key characteristics of frozenset:
# Immutable: Elements cannot be changed after creation. This makes frozenset objects hashable, meaning they can be used as keys in dictionaries or elements within other sets (including other frozensets).
# Unordered: The order of elements is not guaranteed and can vary.
# Unique elements: Duplicate elements are automatically removed during creation.



