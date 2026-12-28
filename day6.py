# Day 6: Lists

fruits = ["apple", "banana", "mango"]
print(fruits[0], fruits[-1], len(fruits))

fruits[1] = "orange"
fruits.append("grapes")
fruits.insert(1, "banana")
print(fruits)

fruits.remove("orange")
fruits.pop()
print(fruits)

marks = [90, 78, 85]
print(sum(marks), max(marks), min(marks))
marks.sort()
print(marks)
marks.sort(reverse=True)
print(marks)

nums = [1, 2, 3, 4, 5, 6]
evens = [num for num in nums if num % 2 == 0]
print(evens)

squares = [num ** 2 for num in nums]
print(squares)

print(nums[1:4])
print(nums[::-1])

tasks = []
tasks.append("Python")
tasks.append("ML")
tasks.append("DSA")
tasks.pop()
print(tasks)