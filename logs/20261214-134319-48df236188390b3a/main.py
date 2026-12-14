data = input().split()
d = {}
for i in range(0, len(data), 2):
  d[data[i]] = data[i+1]
reversed_dict = {}
for k, v in d.items():
  reversed_dict[v] = k
print(reversed_dict)