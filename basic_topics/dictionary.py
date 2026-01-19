

# student = {
#     'name':'jithin',
#     'age': 21,
#     'place': 'trivandrum'
# }
# print(student['name'])


# info = dict(city='tvm',state='kerala')
# print(info)
# print(info.keys())   # prints all the keys
# print(info.values()) # prints all the values
# print(info.items())  # prints all the items in tuple form

# print(info.get('city'))  # prints the value of the key 'city'
# print(info.get('grade')) # prints None if the key is not found

# student['grade']='A+'
# print(student.get('grade'))  
# student['grade']='B+'
# print(student['grade'])  # updates the value of the key 'grade'

# student.pop('age')
# print(student)


# del student['name']   # deletes the key 'name' from the dictionary
# print(student)

# for key in student:
#     print(key,":",student[key])   # prints all key-value pairs

# for value in student.values():
#     print(value)



employees = {
    'emp1' : {
        'name' : 'ashik',
        'age' : 21
    },
    'emp2' : {
        'name' : 'jhon',
        'age' : 22
    },
    'emp3' : {
        'name' : 'lisy',
        'age' : 21
    },
    'emp4' : {
        'name' : 'thomas',
        'age' : 21
    },
    'emp5' : {
        'name' : 'sia',
        'age' : 22
    }
}

print(employees['emp3']['age'])

# try to get dict with only keys
for emp in employees.values():
    print((emp['name']).upper())

# to update 2 keys at a time using update fun
employees.update({'emp4':{'name':'shelby','age':23}, 'emp6':{'name':'mike','age':24}})
print(employees['emp4'])
print(employees['emp6'])

 # copy method
employees_copy = employees.copy()
print(f'Original Employees: {employees}')
print(f'Copied Employees: {employees_copy}')

import copy
employees_copy = copy.deepcopy(employees)
print(f'Original Employees: {employees}')
print(f'Copied Employees: {employees_copy}')

# none while printing x
def return_none(num):
    print(num)
    return None
result = return_none(21)
# print("Returned ", result)

# using lambda function
x = 10
f = lambda x : (print(x), None)[1]
lambda_result = f(x)
print("Returned ",lambda_result)



# def welcome():
#     print('Welcome to coding vibes')
# welcome()

