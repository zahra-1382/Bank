class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")
        self._balance = value

    def deposit(self, amount):
        if amount < 0:
            print("مبلغ واریزی نامعتبر است")
        else:
            self._balance = self._balance + amount

    def withdraw(self, amount):
        if amount > self._balance:
            raise ValueError("موجودی کافی نیست")
        else:
            self._balance = self._balance - amount


account = BankAccount("Ali", 5000)
print(account.balance)

account.deposit(2000)
account.withdraw(1000)

try:
    account.balance = -500
except ValueError as e:
    print(e)
