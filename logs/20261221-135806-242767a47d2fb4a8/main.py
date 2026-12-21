def is_isomorphic(a: str, b: str) -> bool:
    # Add your code here
  return len(set(a))==len(set(b))==len(zip(a,b)):

a, b = input().split()
print(is_isomorphic(a, b))