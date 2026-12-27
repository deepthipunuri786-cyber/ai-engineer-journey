# Day 5: Strings

name = "Deepthi"
print(name[0], name[1], name[-1])
print(name[0:4])
print(name[2:])
print(len(name))
print(name[::-1])

text = "  i love python  "
print(text.strip())
print(text.strip().split())
print(text.count("o"))

city = "Bhimavaram"
temp = 32
print(f"{city} lo temperature {temp} degrees")

word = input("Enter a word: ")
if word == word[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

count = 0
for i in word:
    if i in "aeiouAEIOU":
        count += 1
print("Vowels:", count)