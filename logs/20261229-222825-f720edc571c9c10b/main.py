# Write your code here
import math
class Triangle:
  def __init__(self, initEdge1, initEdge2, initEdge3):
    self.a1 = initEdge1
    self.b2 = initEdge2
    self.c3 = initEdge3
  def get(self):
    a, b, c = self.a1, self.b2, self.c3
    if a>0 and b>0 and c>0 and a+b>c and a+c>b and b+c>a:
      p = (a+b+c)/2
      d = math.sqrt(p*(p-a)*(p-b)*(p-c))
      return d
    return -1
a, b, c = map(int, input().split())
t = Triangle(a, b, c)
d = t.get()
if d == -1:
  print('invalid')
else:
  print(f'{d:.2f}')
    
