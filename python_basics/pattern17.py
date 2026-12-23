n = 5
for i in range(n):
    m = 65
    for j in range(n - i - 1):
        print(end=" ")
    for x in range(i + 1):
        print(chr(m), end = "")
        m += 1
    m -= 1
    for b in range(i):
        m -= 1
        print(chr(m), end= "")
    print()
    