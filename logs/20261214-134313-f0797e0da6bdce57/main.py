t = tuple(map(int, input().split()))
k = int(input())
if len(t)>0:
  k = k%len(t)
  b = t[k:] + t[:k]
else:
  b = t
print(b)