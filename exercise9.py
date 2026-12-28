numbers = [10, 15, 20, 25, 30, 35, 40, 45, 50, 55]

count = 0

for i in numbers:
    if i % 2 == 0:
        count = count + 1

print("Even numbers count:", count)
