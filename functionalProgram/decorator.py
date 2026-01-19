

# def decorator_cal(func):
#     def wrapper(*args):
#         print('calculating two number - ')
#         result = func(*args)
#         print('final output obtained.')
#         return result
#     return wrapper

# @decorator_cal
# def add(num1, num2):
#     return num1 + num2

# @decorator_cal
# def sub(num1, num2):
#     return num1 - num2

# print(add(5, 3))
# print(sub(5, 3))

# class decorator and method decorator

import time

def timer(func):
    def wrapper():
        start = time.time()
        func()  # Run the function
        end = time.time()
        print(f"⏱️ Function took {end - start:.2f} seconds")
    return wrapper

@timer
def slow_function():
    time.sleep(2)
    print("Finished slow task!")

slow_function()

        

