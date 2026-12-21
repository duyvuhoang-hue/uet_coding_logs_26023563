# TODO: Nếu n chưa dương, tiếp tục đọc bằng input().
# TODO: Kiểm tra số dương đầu tiên có nguyên tố không; in True hoặc False.

while True:
  n = float(input())
  if n>0 and n==int(n):
    break
for i in range(2, int(n**0.5)+1):
  if n%i==0:
    print('False')
    break
else:
    print('True')