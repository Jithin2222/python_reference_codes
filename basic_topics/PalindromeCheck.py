

user_input = int(input("Enter a number: "))
original_number = user_input
rev = 0
while user_input != 0:
    rem = user_input % 10
    rev = rev * 10 + rem
    user_input = user_input // 10
print(rev)
if rev == original_number:
    print("The number is a palindrome")
else:
    print("It's not a palindrome")
