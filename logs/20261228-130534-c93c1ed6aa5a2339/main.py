class Student:
  def __init__(self, name):
    self.name = name
    self.scores = []
  def add_score(self, subject, score):
    self.scores[subject] = score
  def avg(self):
    if not self.scores:
      return 0.0
    total = sum(score for _, score in self.scores)
    return round(total / len(self.scores), 2)
  def rank(self):
    average_score = self.avg()
    if average_score >= 8.0:
      return 'Excellent'
    elif average_score >= 6.5:
      return 'Good'
    elif average_score >= 5.0:
      return 'Average'
    else:
      return 'Poor'
name = input().strip()
n = int(input().strip())
student = Student(name)
for _ in range(n):
  data = input().split()
  subject = data[0]
  score = float(data[1])
  student.add_score(student, score)

print(f'{student.name} {student.avg():.2f} {student.rank()}')
if student.scores:
  best_subject = max(student.scores, key=student.scores.get)
  print(best_subject)