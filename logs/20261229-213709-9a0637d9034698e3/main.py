import math
class ComplexNumber:
  def  __init__(self, initRealPart, initImaginaryPart):
    self.a = float(initRealPart)
    self.b = float(initImaginaryPart)
  def  __add__(self, other):
    return ComplexNumber(self.a + other.a, self.b + other.b)
  def __mul__(self, other):
    return ComplexNumber(self.a * other.a - self.b * other.b, self.a * other.b + self.b * other.a)
  def  __abs__(self):
    return float((self.a**2 + self**2)**0.5)
  def conjugate(self):
    return ComplexNumber(self.a, -self.b)
  def __str__(self):
    if self.b >= 0:
      return f'{self.a} + {self.b}'
    else:
      return f'{self.a} - {self.b}'
if __name__ == '__main__':
  a1, b1 = map(float, input().split())
  a2, b2 = map(float, input().split())
  z1 = ComplexNumber(a1, b1)
  z2 = ComplexNumber(a2, b2)
  tong = z1 + z2
  tich = z1 * z2
  modun = abs(z1 * z2)
  print(tong)
  print(tich)
  print(modun)
  print(z1.conjugate())
  print(z2.conjugate())
  
  
  