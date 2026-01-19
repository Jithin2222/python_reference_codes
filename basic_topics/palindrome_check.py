

word = input("Enter your word : ")

def palindrome(input_word):
    if input_word == input_word[::-1]:
        return print("The given word is palindrome")
    else:
        return print("The given word is not palindrome")
palindrome(word)

