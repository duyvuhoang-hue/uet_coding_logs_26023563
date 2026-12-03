def factorial(n: int) -> int:
    # Add your code here
  if n==0:
    return 1
  giaithua = 1
  for i in range(1, n+1):
    giaithua *= i
  return giaithua

n = int(input())
print(factorial(n))