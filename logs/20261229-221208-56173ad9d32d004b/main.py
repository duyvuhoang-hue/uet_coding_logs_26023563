# Write your code here
class TimeStamp:
  def __init__(self, gio, phut, giay):
    self.gio = int(gio)
    self.phut = int(phut)
    self.giay = int(giay)
  def isValid(self):
    if self.gio == 24:
      return self.phut == 0 and self.giay == 0
    return (0 <= self.gio <= 24) and (0 <= self.phut <= 59) and (0 <= self.giay <= 59)
  def nextSecond(self):
    a, b, c = self.gio, self.phut, self.giay
    c += 1
    if c == 60:
      c = 0
      b += 1
      if b==60:
        b=0
        a+=1
        if a == 24:
          a=0
    return TimeStamp(a, b, c)
  def previousSecond(self):
    a, b, c = self.gio, self.phut, self.giay
    c -= 1
    if c < 0:
      c = 59
      b -= 1
      if b<0:
        b=59
        a-=1
        if a<0:
          a=23
    return TimeStamp(a, b, c)
  def __str__(self):
    return f'{self.gio:02d}:{self.phut:02d}:{self.giay:02d}'
if __name__ == '__main__':
  try:
    d = input().strip().split(':')
    if len(d)!=3:
      print('INVALID')
    else:
      ts = TimeStamp(int(d[0]), int(d[1]), int(d[2]))
      if not ts.isValid():
        print('INVALID')
      else:
        print(ts.nextSecond())
        print(ts.previousSecond())
  except ValueError:
    print('INVALID')