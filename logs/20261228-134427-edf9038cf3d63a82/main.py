def a(num):
  return [sum(y< num[i] for y in num[i+1:]) for i in range(len(num))]
num = list(map(int, input().split()))
print(a(num))