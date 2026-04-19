text=str(input("enter a word"))
def count_vowels(word):
 vowels="aeiouAEIOU"
 no =0
 for char in word:
  if char in vowels:
     no +=1
 return no
vowel_count=count_vowels(text)
print("no of vowels:",vowel_count)
    
    
