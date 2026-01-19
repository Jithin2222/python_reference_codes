

nums = [ 10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
#         0   1   2   3   4   5   6   7   8   9



# print(nums[:5]) # upto to 4th index position
# print(nums[5:]) # from 5th index postion to last element
# print(nums[2:7]) # starting from 2nd index pos to 6th pos
# print(nums[:20]) # upto 20 th position here there is only 10 position
# print(nums[15:]) # no val cause of there is no value in 15 index pos
# print(nums[-5:])  # last 5 elements
# print(nums[:-3])  # all except last 3 elements

# print(nums[-15:]) # all elements cause of there is no -15 index pos
# print(nums[-10:-5]) # first 5 elements
# print(nums[-5:-10]) # empty cause of start index is greater than end index

# # by reversing the start and end index with negative step value
# print(nums[-5:-10:-1]) # reverse from -5 to -10 index pos


print(nums[::2]) # step value = 2 so even index pos elements
print(nums[1::2]) # step value =2 so odd index pos elements
print(nums[::-1]) # reverse the list
print(nums[::-2]) # reverse with step value 2
print(nums[8:3:-1]) # from 8th index pos to 4th index pos in reverse order
print(nums[7:2:-1]) # from 7th index pos to 3rd index pos in reverse order
print(nums[2:7:-1]) # empty cause of start index is less than end index with negative step value
print(nums[-3:-8:-2]) # from -3 to -8 index pos with step value 2 in reverse order
print(nums[-1:-6:-1])  # from -1 to -6 index pos in reverse order
print(nums[3:-3:2]) # from 3rd index pos to -3 index pos with step value 2

print(nums[::])  # full list
print(nums[0:0]) # empty list
print(nums[5:5:1]) # empty list because start and end index are same
print(nums[5:5:-1]) # empty list because start and end index are same
print(nums[-1:3:-2]) # from -1 to 4th index pos with step value 2 in reverse order
print(nums[-1:3]) # empty cause of start index is greater than end index with positive step value
print(nums[-3:]) # from -3 to end of list but not in reverse order
print(nums[:-1]) # all except last element
print(nums[:0:-1]) # all except first element in reverse order
print(nums[-11:3]) # empty cause of start index is greater than end index with positive step value
print(nums[3:-11:-1]) # from 3rd index pos to -11 index pos in reverse order
print(nums[3:100:2]) # from 3rd index pos to end of list with step value 2
print(nums[-100:100:3]) # full list with step value 3



