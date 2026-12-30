def a(b):
  n = len(b)
  for i in range(n):
    for j in range(0,n-i-1):
      if b[j]>b[j+1]:
        b[j], b[j+1] = b[j+1], b[j]
  return b
b = list(map(int, input().split()))
print(*a(b))