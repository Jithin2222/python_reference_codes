
# lamda function
'''
square = lambda x : x*x
print(square(2))

addition = lambda a,b : a + b
print(addition(1,2))

# default arguments
division = lambda num1, num2=3 : num1 / num2
print(division(6))
print(division(10,2))

largest_num = lambda num1, num2, num3 :  num1 if ( num1 > num2 and num1 > num3 ) else ( num2 if num2 > num3 else num3 )
print(largest_num(1,2,3))

# odd or even

odd_even = lambda number : "even" if number%2==0  else "odd" 
print(odd_even(11))

'''
'''
#Recursive func

def factorial(number):
    #base case
    if number == 0 or number == 1:
        return 1
    #recursive case
    else:
        return number * factorial( number-1 )
print("The factorial of the given number is : ",factorial(0))
# 5 * 4 = 20
# 20 * 3 = 60
# 60 * 2 = 120
# 120 * 1 = 120 - exiting the loop

'''
# work - fibonacci series

from functools import reduce
# using reduce() - correct one
fibonacci1 = lambda n: reduce(lambda x, _: x + [x[-1] + x[-2]], range(n-2), [0,1])
print(fibonacci1(10))

# without reduce() - incorrect logic 

fibonacci2 = lambda n : [0, 1] + [sum([0, 1][i-2:i]) for i in range(2,n)]
print(fibonacci2(10))
