# Day 4: elif, nested if and loops

# elif
marks = int(input("Marks: "))

if marks >= 90:
    print("A Grade")
elif marks >= 75:
    print("B Grade")
elif marks >= 50:
    print("Pass")
else:
    print("Fail")

temp = int(input("Temperature: "))

if temp >= 30:
    print("Hot")
elif temp >= 20:
    print("Warm")
else:
    print("Cold")

# nested if
username = input("Username: ")
password = input("Password: ")

if username == "Deepthi":
    if password == "1234":
        print("Login success")
    else:
        print("Wrong password")
else:
    print("Wrong username")

# for loop
for i in range(1, 11):
    print(i, end=" ")

print()

# while loop
i = 5
while i > 0:
    print(i)
    i -= 1

# loop + if
for i in range(1, 21):
    if i % 2 == 0:
        print(i)