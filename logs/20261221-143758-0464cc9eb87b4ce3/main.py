def classifyNumber(n):
    # add your code here
  while True:
    if n>0:
      break
  tong = 0
  for i in range(1,n):
    if n%i==0:
      tong += i
  if tong == n:
    return 0
  elif tong < n:
    return -1
  else:
    return 1
    

n = int(input())
print(classifyNumber(n))