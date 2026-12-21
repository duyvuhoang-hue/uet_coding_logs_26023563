def is_isomorphic(a: str, b: str) -> bool:
    # Add your code here
  word = word.lower()
  available = available.lower()
  for a in word:
    if a not in available:
      return False
  return True

def uses_all(word: str, required: str) -> bool:
    # Add your code here
  word = word.lower()
  required = required.lower()
  for a in required:
    if a not in word:
      return False
  return True

word = input()
a = input()
print(uses_only(word, a))
print(uses_all(word, a))
  

a, b = input().split()
print(is_isomorphic(a, b))