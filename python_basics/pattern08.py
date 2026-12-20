n = 5

for i in range(n - 1, -1, -1):
    for j in range(n - i - 1):
        print(end= " ")
    for m in range(2 * i + 1):
        print("*", end= "")
    for x in range(n - i - 1):
        print(end= " ")
    print()