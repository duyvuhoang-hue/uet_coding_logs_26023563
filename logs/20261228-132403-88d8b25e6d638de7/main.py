s = input().strip()
k = int(input().strip())
xoa = len(s)-k
stack = []
for chu_so in s:
  while xoa>0 and stack and stack[-1] < chu_so:
    stack.pop()
    xoa -= 1
    stack.append(chu_so)
ket_qua = ''.join(stack[:k])
print(ket_qua)