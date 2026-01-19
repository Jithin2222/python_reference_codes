student_details =[ "kevin",21,"Amsterdam"]

#adding elements
student_details.append(["Bsc","CS","Emmanuel College"]) # nested list
student_details.extend(["JavaScript","Python"])  # adding multiple elements
student_details.insert(3,100)  # adding at specific index
print(student_details[4][1])  # accessing nested list element

#removing elements
student_details.pop(3)
student_details.remove("JavaScript")
# student_details.clear()
print(student_details)

#reverse
student_details.reverse()
print(student_details)

#sort
# student_details.sort()
# print(student_details.sort)

#sort
nm=[1,2,3,4,657,44,9]
nm.sort()
print(nm)

#sorted
print(sorted(nm))

#BUBBLE SORT

#Concatination
cart1=["Laptop","Mobile","Watch","Headset"]
cart2=["Headphone","Shoes","Ornaments"]
final_cart= cart1 + cart2
print(final_cart)

#repeatition
print(final_cart*2)

#Membership
if "Laptop" in cart1:
    print("Product Available")

#
for item in final_cart:
    print("*",item)

count=0
i=0
while i<len(final_cart):
    count+=1
    i+=1
print("Total Count:",count)