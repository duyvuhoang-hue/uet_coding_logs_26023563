def a(danhsach):
  somax = danhsach[0]
  lanmax = 0
  for x in danhsach:
    solan = danhsach.count(x)
    if solan>lanmax:
      lanmax = solan
      somax = x
  return f'{somax} xuat hien nhieu nhat, som nhat, {lanmax} lan'
  
danhsach = list(map(int, input().split()))
print(a(danhsach))