import ast 
def lam_phang(ds):
  kq = []
  for pt in ds:
    if isinstance(pt, list):
      kq.extend(lam_phang(pt))
    else:
      kq.append(pt)
  return kq
ds = ast.literal_eval(input().strip())
print(lam_phang(ds))