def classifyNumber(n):
    # add your code here
  tong = 0
  for i in range(1,n):
    if n%i==0:
      tong += i
  if tong == n:
    print('0')
  elif tong < n:
    print('-1')
  else:
    print('1')
    

n = int(input())
print(classifyNumber(n))