# Write your code
def uese_only(word: str, available: str) -> bool:
    return set(word.lower()) <= set(available.lower())
def uese_all(word: str, required: str) -> bool:
    return set(required.lower()) <= ser(word.lower())
def check_word(word: str, available: str, required: str) -> bool:
    return len(word) >= 4 and uese_all(word, required) and uese_only(word, available)
def check_word(word: str, available: str, required: str) -> int:
    if not check_word(word, available, required):
      return 0
    return (1 if len(word) == 4 else len(word)) + (7 if uese_all(word, available) else 0)
available = input().strip()
required = input().strip()
total = 0
for _ in range(int(input())):
    word = input().strip()
    score = word_score(word, available, required)
    total += score
    print(word, score)
print('Total:', total)