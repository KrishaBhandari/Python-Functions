
word = input("Enter a word to check whether it is palindrome or not : ")

reverse = word[::-1]

if word == reverse:
    print("The entered word is palindrome")
else:
    print("The entered word is not palindrome")