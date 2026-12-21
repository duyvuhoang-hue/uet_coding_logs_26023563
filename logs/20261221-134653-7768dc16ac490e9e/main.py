a = int(input())
b = int(input())
c = int(input())
if a==0:
  if b==0:
    if c==0:
      print('Vo so nghiem')
    else:
      print('Vo nghiem')
  else:
    x = -c/b
    print(f'Nghiem x = {x:.2f}')
else:
  