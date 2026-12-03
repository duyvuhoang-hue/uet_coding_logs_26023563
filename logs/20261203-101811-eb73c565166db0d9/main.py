def swap(a, b) -> (int, int):
    # Add your code here
  return b, a

x, y = map(int, input().split())
x, y = swap(x, y)
print(x, y)