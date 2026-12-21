n, k = map(int, input().split())
for tien in range(1,k+1):
  lui = k - tien
  if 2*tien-lui==n:
    print('YES')
    break
else:
  print('No')
    
  
