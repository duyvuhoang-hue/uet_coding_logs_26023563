# TODO: Nếu n chưa dương, tiếp tục đọc bằng input().
# TODO: Kiểm tra số dương đầu tiên có nguyên tố không; in True hoặc False.
while True:
  n = int(intput())
  if n>0:
    break
for i in range(2, int(n**0.5)+1):
  if i%j==0:
    print('False')
    break
  else:
    print('True')