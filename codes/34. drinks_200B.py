n = int(input())

p = list(map(float, input().split()))

v_minuman = 0

for i in range(n):
    p[i] = p[i] / 100
    v_minuman += p[i]

v_koktail = v_minuman / n

print(v_koktail * 100)
