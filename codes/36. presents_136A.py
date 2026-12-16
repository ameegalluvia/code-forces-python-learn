n = int(input())
p = list(map(int, input().split()))

j = []

m = 1

while m <= n:
    for i in range(n):
        if p[i] == m:
            j.append(i + 1)
            m += 1

print(*j)
