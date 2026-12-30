class BankAccount:
  def __init__(self, owner, balance):
    self.owner = owner
    self.balance = balance
  def deposit(self, amount):
    if amount>0:
      self.balance += amount
  def withdraw(self, amount):
    if 0< amount <= self.balance:
      self.balance -= amount
  def __str__(self):
    return f'{self.owner}: {self.balance:. 2f}'
ten, so_du = input().split()
tk = BankAccount(ten, float(so_du))
n = int(input())
for i in range(n):
  lenh, so_tien = input().split()
  so_tien = float(so_tien)
  if lenh == 'DEPOSIT':
    tk.deposit(so_tien)
  elif lenh == 'WITHDRAW':
    tk.withdraw(so_tien)
print(f'{tk.balance:.2f}')