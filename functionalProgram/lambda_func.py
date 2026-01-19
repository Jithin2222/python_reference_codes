
#Lambda function's


s1 = "Python Lambda Functions"
s2 = lambda func: func.upper()
print(s2(s1))

new_list = [1, 2, 3, 4, 5, 6, 7]
squared_list = list(map(lambda x: x*x, new_list)) 
print(squared_list)

list2 = [10, 11, 12, 13, 14, 15, 16, 17]
result = list(filter(lambda x: x%2==0, list2))
print(result)

list_tuple = [
    ('jithin', 21, 'trivandrum'),
    ('Amal', 19, 'kozhikode'),
    ('sherly', 18, 'Malaouram'),
    ('adam', 26, 'varkala'),
]
sorted_list = sorted(list_tuple, key = lambda element: element[1])
print(sorted_list)


new_set = {10, 20, 30, 40, 50}
multiplied = set(map(lambda x: x*10, new_set))
print(multiplied)


employees = {
    'shreya' : 21,
    'shwan' : 20,
    'merlin' : 19,
    'kevin' : 18,
    'jake' : 22
}
sorted_dict = dict(sorted(employees.items(), key= lambda item: item[1]))
print(sorted_dict)

from functools import reduce

sample_list = [1, 2, 3, 4]
sum_of_elements = reduce(lambda x,y: x+y, sample_list)
print(sum_of_elements)

# lambda works -create a constructor : name and marks, self.name and self.status, evaluate the student marks whether they pass or fail, define lambda instead of self.status(self.status = lambda expression): mark>40 = pass else fail
# work out - lambda function in python - usage in function


# Comprehenshion

# suntax [expression for item in iterable if condition]

#list comprehenshion
numbers = [10, 21, 14, 41, 56, 91]
odd_num = [item for item in numbers if item%2!=0]
print(odd_num)

#dict comprehenshion
cubes = {item: item**3 for item in range(1, 11)}
print(cubes)

# work - rest of the program of comprehension from browser