d1 = eval(input())
d2 = eval(input())
res = {}
all_keys = sorted(set(d1.keys()) | set(d2.keys()))
for k in all_keys:
  res[k] = d1.get(k, 0) + d2.get(k, 0)
print(res)