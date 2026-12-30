def a(num):
  return [sum(y< num[i] for y in num[i+1:]) for i in range(len(num))]
num = eval(input())
print(a(num))