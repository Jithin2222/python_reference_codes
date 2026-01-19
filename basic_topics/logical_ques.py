
# 1 - In 3 chances cut the cake into 8 pieces

# pieces = 1

# for cut in range(1, 4):
#     pieces *= 2
#     print(f"After cut {cut}, you have {pieces} pieces")
# print(f"\nTotal pieces after 3 cuts: {pieces}")

# 2 - Duplicate missing elements in array

arr = [1,2,3,4,6,6,7,7,9]
# finding the duplicates
duplicates = []
seen = set()
for num in arr:
    if num in seen:
        duplicates.append(num)
    else:
        seen.add(num)
# finding missing numbers 
missing = [i for i in range(1, max(arr) + 1) if i not in arr]
print("Array : ",arr)
print("Duplicates : ",duplicates)
print("Missing : ", missing)

# 3 - 