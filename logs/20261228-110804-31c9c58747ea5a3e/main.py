class Date:
    def __init__(self, day, month, year):
        #your code here
      self.day = day 
      self.month = month
      self.year = year

    def is_valid(self):
       #your code here
      if self.year < 1 or self.month < 1 or self.month>12 or self.day < 1:
        return False
      if self.month in (1, 3, 5, 7, 8, 10, 12):
        max_day = 31
      elif self.month in (4, 6, 9, 11):
        max_day = 30
      else:
        if (self.year % 400 == 0) or (self.year % 4 == 0 and self.year % 100 != 0):
          max_day = 29
        else:
          max_day = 28
      if self.day>max_day:
        return False
      return True

    def next_day(self):
        #your code here
      if self.month in (1, 3, 5, 7, 8, 10, 12):
        max_day = 31
      elif self.month in (4, 6, 9, 11):
        max_day = 30
      else:
        if (self.month % 400 == 0) or (self.year % 4 == 0 and self.year % 100 != 0):
          max_day = 29
        else:
          max_day = 28
      self.day += 1
      if self.day > max_day:
        self.day = 1
        self.month += 1
        if self.month>12:
          self.month = 1
          self.year += 1
      
      

# Nhap du lieu
s = input().strip()
d, m, y = map(int, s.split("/"))

date1 = Date(d, m, y)

if not date1.is_valid():
    print("INVALID")
else:
    date1.next_day()
    print(f"{date1.day:02d}/{date1.month:02d}/{date1.year}")
