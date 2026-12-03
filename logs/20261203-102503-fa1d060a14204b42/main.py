def sum_of_digits(n: int) -> int:
    # Add your code here
  tong = 0
  while n>0:
    tong += n%10
    n //= 10
  return tong

n = int(input())
print(sum_of_digits(n))