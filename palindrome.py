#palindrome
word=str(input("enter any word"))
reverse=word[::-1]
if word==reverse:
    
    print("it is a palindrome")
else:
    print("not a palindrome")
