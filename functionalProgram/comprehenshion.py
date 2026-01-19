
# set comprehenshion
set_of_numbers = [1, 2, 3, 4, 5, 5, 6, 7, 7]
result = {num for num in set_of_numbers if num%2==0}
print(result)

squared = {num**2 for num in range(1, 6)}
print(squared)

# Generator comprehensions

res = (num for num in range(10) if num%2==0)
print(list(res))



new_list = ['amal', 'jithin', 'kevin', 'son']
uppercasing = [name.upper() for name in new_list]
print(uppercasing)

random_num = [12, 15, 18, 20, 25, 30, 35]
squaring = [num**2 for num in random_num]
print(squaring)

student_list = ['jithin', 'amal', 'kevin', 'son']
filtering_stud = [name for name in student_list if 'a' in name]
print(filtering_stud)







