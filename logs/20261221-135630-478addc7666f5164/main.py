a = float(input())
b = float(input())
c = float(input())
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
  denta = (b**2-4*a*c)
  if denta < 0:
    print('Vo nghiem')
  elif denta == 0:
    x = -b/(2*a)
    print(f'Nghiem kep x = {x:.2f}')
  else:
    x1 = (-b-denta**0.5)/(2*a)
    x2 = (-b+denta**0.5)/(2*a)
    if x1<x2:
      print(f'Nghiem x1 = {x1:.2f}, x2 = {x2:.2f}')
    else:
      x1, x2 = x2, x1
      print(f'Nghiem x1 = {x1:.2f}, x2 = {x2:.2f}')
      
  