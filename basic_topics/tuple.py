

tuple_fruit = ('apple','banana','strawberry','lemon','kiwi','orange')
(red, yellow, pink, *green) = tuple_fruit
print(red, yellow, pink, tuple(green))
# * multiple entries

# Syntax
# tuple_name = (value1, value2, value3)
# var1, var2, var3 = tuple_name

tuple_num = (1, 2, 3, 4, 5, 6, 7, 8, 9)
(a, *b, c) = tuple_num
(f, *g)=b
print(a)
print(tuple(b))
print(c)

print(f)
print(tuple(g))

# write a program to take tuple and count of each element
# - x=tuple(input("enter the tuple elements"))