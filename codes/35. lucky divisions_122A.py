n = int(input())
m = [int(angka) for angka in str(n)]

if set(m).issubset({4, 7}):
    print("YES")
elif (
    n % 4 == 0
    or n % 7 == 0
    or n % 47 == 0
    or n % 74 == 0
    or n % 447 == 0
    or n % 474 == 0
    or n % 477 == 0
):
    print("YES")
else:
    print("NO")
