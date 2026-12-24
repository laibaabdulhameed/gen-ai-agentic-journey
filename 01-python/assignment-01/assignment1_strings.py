# Task 1: Take a first name and last name as input and print the full name in title case.
first_name = input("Enter your first name: ").strip().title()
last_name = input("Enter your last name: ").strip().title()
print(f"Full Name: {first_name} {last_name}")

# Task 2: Take a sentence as input and print its total length, and its length without spaces.
text = input("Enter a sentence: ").strip()
length = len(text)
print(f"Total Length: {length} ")
for i in text:
    if i == " ":
        length -= 1
print(f"Length without including spaces: {length}")

#Task 3: Given text = "Saylani Mass IT Training" , print the first 7 characters,  the last 8 characters,
#and the whole string reversed using slicing.
text = "Saylani Mass IT Training"
print(f"First 7 characters: {text[0:7]}")
starting_indice = len(text)-8 #16
print(f"Last 8 characters: {text[-16:]}") #using no stop position to include last char too
print(f"Reversed String: {text[::-1]}") 

# Task 4: Take a word as input and count how many vowels (a, e, i, o, u)it has. 
# It should work for both upper and lower case.
text = input("Enter a text: ").strip().lower()
count = 0
vowels = ["a","e","i","o","u"]
for i in text:
    if i in vowels:
        count += 1
print(f"Total vowels in {text}: {count}")

# Task 5: ake a word as input and print whether it is a palindrome.Ignore case
text = input("Enter a text: ").strip()
forward_sequence = text[:].lower()
backward_sequence = text[::-1].lower()
if forward_sequence == backward_sequence:
    print(f"{text} is palindrome.")
else:
    print(f"{text} is not palindrome.")

# Task 6: Take a sentence as input and print how many words it contains, and the longest word.
sentence = input("Enter the sentence: ").strip()
words = sentence.split()
total = len(words)
print(f"Words: {total}")
# longest word
longest_word = words[0]
for word in words:
    if len(word) >= len(longest_word):
        longest_word = word
print(f"Longest: {longest_word}")

# Task 7:Given msg = " I love Java. Java is great! " , remove the extra spaces at both ends and 
# replace every Java with Python .
msg = " I love Java. Java is great! " 
# strip to remove the extra spaces on both sides
print(msg.strip())
# replacing java with python
print(msg.replace("Java", "Python"))

# Task 8: Take an email address as input and print the username(before @ ) and the domain 
# (after @ ). Do not use split() ; use find() and slicing.
email = input("Enter your email: ").strip()
position = email.find("@")
user_name = email[:position]
domain = email[position+1:]
print(f"Username: {user_name}, Domain: {domain}")

# Task 9: Pasword strength
pswd = input("Enter your pasword: ").strip()
conditions = {
    "uppercase":False,
    "lowercase":False,
    "digit":False
}
if len(pswd) < 8:
        print("Week: length is less than 8.")
else:
    for i in pswd:
        if i.islower():
            conditions["lowercase"] = True
        if i.isupper():
            conditions["uppercase"] = True
        if i.isdigit():
            conditions["digit"] = True

    for condition in conditions:
        if conditions[condition] == False:
            print(f"Weak: no {condition}")
            break
    else:
        print("Strong")

# Task 10: character frequency
word = input("Enter the word: ").strip().lower()
characters = {}
for i in word:
    if i in characters:
        characters[i] += 1
    else:
        characters[i] = 1

for key, value in characters.items():
    print(f"{key}: {value}")

