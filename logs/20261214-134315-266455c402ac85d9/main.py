nums = list(map(int, input().split()))
result = {'positives': 0,'negatives': 0,'zeros': 0}
for num in nums:
  if num > 0:
    result['positives'] += 1
  elif num < 0:
    result['negatives'] += 1
  else:
    result['zeros'] += 1
print(result)