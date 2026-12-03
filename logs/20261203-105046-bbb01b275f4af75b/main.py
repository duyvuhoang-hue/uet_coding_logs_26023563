# Write your code
def uses_only(word: str, available: str) -> bool:
    return set(word.lower()) <= set(available.lower())
def uses_all(word: str, required: str) -> bool:
    return set(required.lower()) <= set(word.lower())
def check_word(word: str, available: str, required: str) -> bool:
    return len(word) >= 4 and uses_all(word, required) and uses_only(word, available)
def word_score(word: str, available: str, required: str) -> int:
    if not check_word(word, available, required):
      return 0
    return (1 if len(word) == 4 else len(word)) + (7 if uses_all(word, available) else 0)
available = input().strip()
required = input().strip()
total = 0
for _ in range(int(input())):
    word = input().strip()
    score = word_score(word, available, required)
    total += score
    print(word, score)
print('Total:', total)