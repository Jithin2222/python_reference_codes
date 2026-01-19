
# Question - find the middle and swap to find the reverse of the element in the list

# 1 - first method

new_list = [1,2,3,4,5]
n = len(new_list)
mid = n // 2  # for finding the middle index

for i in range(mid):
    new_list[i], new_list[n-1-i] = new_list[n-1-i], new_list[i]

print(new_list)

'''
Working priciple -
1 step - Identify start, end, and middle --
Indexes:  0   1   2   3   4   5
Values:   1   2   3   4   5   6
n = 6
mid = n//2 = 3

2 step - Swap first and last (i=0) --
Swap my_list[0] and my_list[5]:
[6, 2, 3, 4, 5, 1]

3 step - Swap second and second-last (i=1) --
Swap my_list[1] and my_list[4]:
[6, 5, 3, 4, 2, 1]

4 step - Swap third and third-last (i=2) --
Swap my_list[2] and my_list[3]:
[6, 5, 4, 3, 2, 1]
'''

# 2nd method - using a for loop

second_list = [10,20,30,40,50]
reversed_list = []
for i in range(len(second_list)-1, -1, -1):  # counts backward from last index to 0.
    reversed_list.append(second_list[i])  # adds each element in reverse order
print(reversed_list)