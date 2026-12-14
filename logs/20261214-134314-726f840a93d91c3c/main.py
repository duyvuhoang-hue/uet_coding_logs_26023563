s = input().strip()
result= {}
pairs = s.split()
for pair in pairs:
  key, value = pair.split(':', 1)
  if key not in result:
    result[key] = []
  result[key].append(value)
print(result)