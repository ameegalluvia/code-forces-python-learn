n = int(input())

masukan = []

hasil = 1

for i in range(n):
    a = int(input())
    masukan.append(a)

for i in range(n - 1):
    if masukan[i] != masukan[i + 1]:
        hasil += 1

print(hasil)
