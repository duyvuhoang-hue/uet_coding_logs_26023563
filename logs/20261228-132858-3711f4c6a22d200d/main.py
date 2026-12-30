# Write your code here
def count_occurrences(arr: list, x: int) -> int:
  a = 0
  for i in arr:
    if i == x:
      a += 1
  return a
arr = list(map(int, input().split()))
x = int(input())
print(count_occurrences(arr,x))
