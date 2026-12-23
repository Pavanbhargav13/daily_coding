n = 5

for i in range(n, 0, -1):
    m = 65
    for j in range(i):
        print(chr(m), end= " ")
        m += 1
    print()
    