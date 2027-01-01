# Day 7: Tuples & Dictionaries

point = (10, 20)
x, y = point
print(x, y)

a, b = 5, 10
a, b = b, a
print(a, b)

student = {"name": "Deepthi", "age": 20}
student["age"] = 21
student["city"] = "Mangalagiri"
print(student)

print(student.get("marks"))
print(student.get("marks", 0))

for key, value in student.items():
    print(key, value)

print("name" in student)

student.pop("city")
print(student)

word = "apple"
count = {}
for letter in word:
    count[letter] = count.get(letter, 0) + 1
print(count)

marks = {"Python": 90, "ML": 85, "DSA": 95}
print(sum(marks.values()))