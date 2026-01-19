import os


original_file = "crud_operation.txt"

with open(original_file,"w") as file:
    for i in range(201):
        file.write(f"Entry {i}: This is line {i}\n")
    print("file created successfully")


with open(original_file, "r") as file:
    lines = file.readlines()  # read all lines into a list
    for i in lines[:60]:
        print(i.strip()) 
    # print(file.readline())

# update

print(lines[3])
lines[3] = "entry 4 : this line is updated"
print(f"After updation {lines[3]}")

lines = [line for line in lines if "Entry 80" not in line]
for i in range(1,120):
    print(i)
    print(lines[i].strip())

# new_list = [expression for item in iterable if condition]

# update - add extra 100 (from 201 - 301) numbers and add it to the new updated list
