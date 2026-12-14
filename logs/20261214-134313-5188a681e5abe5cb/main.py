a = list(map(int, input().split()))
b = []
tong = 0
for i in a:
  tong += i
  b.append(tong)
print(b)