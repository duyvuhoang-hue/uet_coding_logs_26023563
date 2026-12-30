import math

class Point:
    def __init__(self, x, y):
      self.x = x
      self.y = y
	#your code here
    def is_origin(self):
      return self.x == 0 and self.y == 0
	#your code here

    def is_on_y_axis(self):
      return self.x == 0
        #your code here

    def is_on_x_axis(self):
      return self.y == 0
        #your code here

    def distance_to(self, other):
      return ((self.x - other.x)**2+(self.y-other.y)**2)**0.5
       #your code here


# Input data
x, y = map(float, input().split())

M = Point(x, y)
O = Point(0, 0)

# Kiem tra vi tri cua M
if M.is_origin():
    print("M la goc toa do")
elif M.is_on_y_axis():
    print("M nam tren truc tung")
elif M.is_on_x_axis():
    print("M nam tren truc hoanh")
else:
    print("M khong nam tren truc nao")

# Tinh khoang cach toi 1 diem (Goc toa do)
dist = M.distance_to(O)
print(f"{dist:.2f}")
