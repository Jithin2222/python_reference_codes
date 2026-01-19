

#Numeric Types - Integers, Float, Neg, Complex


num1 = 10
print(type(num1))
num2 = 20.5
print(type(num2))
num3 = -20
print(type(num3))
num4 = 4.3j
print(type(num4))

# print("num1:", num1, "type:", type(num1), "num2:", num2, "type:", type(num2))
# # formating - f
# print(f"num1: {num1} (type: {type(num1)}) num2: {num2} (type: {type(num2)})")  

#Sequence Type - string, List, Tuple, Range
string = 'name'
print(type(string))

#List
languages = ['python', 'java', 'javascript']
print(type(languages))

#Boolean
is_present = True
print(type(is_present))

#Tuple - ()
food = ('biriyani', 'noodles', 'icecream')
print(type(food))

#set - {}
numbers = {1,2,2,5,5,6} 
print('Numbers : ', numbers)
print(type(numbers))

#Frozen Set  --  Immutable version of set
frozenSet = frozenset({1,2,3,4,5,6})
print('Frozen Set : ', frozenSet)
print(type(frozenSet))

#Mapping Type - Dictionary
student = {
    'name' : 'jithin',
    'age' : 21,
    'course' : 'python'
}
print(type(student))
print('Student : ', student)

#idof - memory address
number1 = 10
number2 = 10
print(id(number1))
print(id(number2))

list1 = [10, 20, 30, 40, 50]
list2 = [10, 20, 30, 40, 50]
print(id(list1))
print(id(list1))

