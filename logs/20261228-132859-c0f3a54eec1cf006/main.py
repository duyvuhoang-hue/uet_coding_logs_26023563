a = list(map(int, input().split()))
x = int(input())
cap = 0
n = len(a)
for i in range(n):
  for j in range(i+1, n):
    if a[i]+a[j]==x:
      cap += 1
print(cap)