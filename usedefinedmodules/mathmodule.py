

def add(num1, num2):
    return num1 + num2

def sub(num1, num2):
    return num1 - num2

print("The file will always run when it's imported or executed")

if __name__ == "__main__":
    print(add(1,2))



'''
What are Dunder Methods?

Dunder methods (also called magic methods or special methods) are built-in methods in Python that start and end with double underscores
What are __name__ and __main__ in Python?

Every Python file (module) automatically has a built-in variable called __name__.
It helps Python understand whether a file is being run directly or imported into another file.
1. When you run a Python file directly

If you run a file directly (like python myfile.py),
Python sets:

__name__ = "__main__"
Priyamvada B S
10:36
2. When the file is imported as a module

If the same file is imported into another file, Python sets:

__name__ = "<filename>"

'''