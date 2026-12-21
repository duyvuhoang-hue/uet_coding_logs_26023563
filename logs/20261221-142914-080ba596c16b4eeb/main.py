n, k = map(int, input().split())
for tien in range(0,k+1):
  lui = k - tien
  if 2*tien-lui==n:
    print('YES')
    break
else:
  print('NO')
    
  
