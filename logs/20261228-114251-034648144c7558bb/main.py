import math
class Fraction:
  def __init__(self, num, den):
    sign = -1 if den<0 else 1
    g = math.gcd(num, den)
    self.num = sign*num//g
    self.den = abs(den)//g
  def add(self, other):
    return Fraction(
      self.num * other.den + other.num * self.den, self.den*other.den
    )
  def sub(self, other):
    return Fraction(
      self.num * other.den - other.num * self.den, self.den*other.den
    )
  def mul(self, other):
    return Fraction(self.num*other.num, self.den*other.den)
  def div(self, other):
    return Fraction(self.num*other.den, self.den*other.num)
  def __str__(self):
    return f'{self.num}/{self.den}'
a, b, op, c, d = input().split()
f1, f2 = Fraction(int(a), int(b)), Fraction(int(c), int(d))
print(
  {'+': f1.add, '-': f1.sub, '*': f1.mul, '/': f1.div}[op](f2)
)