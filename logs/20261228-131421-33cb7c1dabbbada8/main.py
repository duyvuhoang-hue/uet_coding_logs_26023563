import ast
def a(b):
  if not b:
    return 0
  n = len(b)
  c = [1]*n
  for i in range(1, n):
    for j in range(i):
      if b[i]>b[j]:
        c[i] = max(c[i], c[j]+1)
  return max(c)
b = ast.literal_eval(input())
print(a(b))