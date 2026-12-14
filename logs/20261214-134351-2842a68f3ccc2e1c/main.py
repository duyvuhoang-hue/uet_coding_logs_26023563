a = list(map(int, input().split()))
k = int(input())
b = []
for i in range(len(a)):
  for j in range(i+1, len(a)):
    if a[i] + a[j] ==k:
        c =(a[i], a[j])
        if c not in b:
          b.append(c)
b.sort()
print(b)