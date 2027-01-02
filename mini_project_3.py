from abc import ABC, abstractmethod

class BankError(Exception):
    pass

class Transaction:
    def __init__(self, kind: str, amount: int, other_id: str = None):
        self.kind = kind
        self.amount = amount
        self.other_id = other_id
    
    def __str__(self):
        if self.other_id is not None:
            return f"{self.kind} {self.amount} {self.other_id}"
        else:
            return f"{self.kind} {self.amount}"

class Account(ABC):
    def __init__(self, account_id: str, owner: str, balance: int):
        if balance < self.min_balance:
            raise BankError("invalid amount")

        self.account_id = account_id
        self.owner = owner
        self._balance = balance
        self._history = []

        self._history.append(Transaction("OPEN", balance))

    @property
    def balance(self):
        return self._balance
    
    def history(self):
        return "; ".join(str(transaction) for transaction in self._history)

    def deposit(self, amount):
        if amount <= 0:
            raise BankError("invalid amount")
        self._balance += amount
        self._history.append(Transaction("DEPOSIT", amount))

    def withdraw(self, amount):
        if amount <= 0:
            raise BankError("invalid amount")
        balance_after_withdraw = self._balance - amount
        if balance_after_withdraw < self.min_balance:
            raise BankError("insufficient funds")
        self._balance -= amount
        self._history.append(Transaction("WITHDRAW", amount))
    
    @abstractmethod
    def apply_month_end(self):
        pass


class SavingAccount(Account):
    min_balance = 50000
    label = "Savings"

    def apply_month_end(self):
        interest = self._balance // 100
        if interest > 0:
            self._balance += interest
            self._history.append(Transaction("INTEREST", interest))
        
class CheckingAccount(Account):
    min_balance = -500000
    label = "Checking"

    def apply_month_end(self):
        if self._balance < 0:
            overdraft = (-self._balance) * 2 // 100
            
            if overdraft > 0:
                self._balance -= overdraft
                self._history.append(Transaction("OVERDRAFT_FEE", overdraft))

class Bank:
    def __init__(self):
        self._accounts = {}

    def open_account(self, kind: str, id: str, owner: str, amt: int):
        if id in self._accounts:
            raise BankError("duplicate account")

        if kind == "Savings":
            account = SavingAccount(id, owner, amt)
        elif kind == "Checking":
            account = CheckingAccount(id, owner, amt)
        else:
            raise BankError("invalid account type")
        self._accounts[id] = account

    def get_account(self, id: str) -> Account:
        if id not in self._accounts:
            raise BankError("account not found")
        return self._accounts[id]
    
    def transfer(self, from_id: str, to_id: str, amount: int):
        from_account = self.get_account(from_id)
        to_account = self.get_account(to_id)

        if from_id == to_id:
            raise BankError("same account") 

        if amount <= 0:
            raise BankError("invalid amount")
        
        balance_after_transfer = from_account.balance - amount
        if balance_after_transfer < from_account.min_balance:
            raise BankError("insufficient funds")
        
        from_account._balance -= amount
        to_account._balance += amount
        from_account._history.append(Transaction("TRANSFER_OUT" , amount, to_id ))
        to_account._history.append(Transaction("TRANSFER_IN" , amount, from_id ))
        
    def month_end(self):
        for account in self._accounts.values():
            account.apply_month_end()

    def report(self) -> str:
        len_of_accounts = len(self._accounts)
        total_balance = 0
        for account in self._accounts.values():
            total_balance += account.balance
        
        return f"Accounts: {len_of_accounts}, total balance: {total_balance}"

#INPUT:

bank = Bank()

# ==================================
# TEST 1: OPEN ACCOUNT
# ==================================
print("===== TEST 1: OPEN ACCOUNT =====")

bank.open_account("Savings", "S001", "Khoa", 100000)
bank.open_account("Checking", "C001", "Nam", 200000)

print(bank.get_account("S001").balance)
print(bank.get_account("C001").balance)

print(bank.get_account("S001").history())
print(bank.get_account("C001").history())


# ==================================
# TEST 2: DEPOSIT
# ==================================
print("\n===== TEST 2: DEPOSIT =====")

bank.get_account("S001").deposit(50000)

print(bank.get_account("S001").balance)
print(bank.get_account("S001").history())


# ==================================
# TEST 3: WITHDRAW
# ==================================
print("\n===== TEST 3: WITHDRAW =====")

bank.get_account("S001").withdraw(30000)

print(bank.get_account("S001").balance)
print(bank.get_account("S001").history())


# ==================================
# TEST 4: TRANSFER
# ==================================
print("\n===== TEST 4: TRANSFER =====")

bank.transfer("S001", "C001", 20000)

print(bank.get_account("S001").balance)
print(bank.get_account("C001").balance)

print(bank.get_account("S001").history())
print(bank.get_account("C001").history())


# ==================================
# TEST 5: MONTH END - SAVINGS
# ==================================
print("\n===== TEST 5: SAVINGS INTEREST =====")

bank.month_end()

print(bank.get_account("S001").balance)
print(bank.get_account("S001").history())


# ==================================
# TEST 6: CHECKING OVERDRAFT FEE
# ==================================
print("\n===== TEST 6: OVERDRAFT FEE =====")

bank.open_account("Checking", "C002", "An", -100000)

bank.month_end()

print(bank.get_account("C002").balance)
print(bank.get_account("C002").history())


# ==================================
# TEST 7: ERROR HANDLING
# ==================================
print("\n===== TEST 7: ERROR HANDLING =====")

try:
    bank.open_account("Savings", "S001", "Khoa", 100000)
except BankError as e:
    print("ERROR:", e)

try:
    bank.get_account("X001")
except BankError as e:
    print("ERROR:", e)

try:
    bank.get_account("S001").deposit(0)
except BankError as e:
    print("ERROR:", e)

try:
    bank.get_account("S001").withdraw(999999)
except BankError as e:
    print("ERROR:", e)

try:
    bank.transfer("S001", "S001", 1000)
except BankError as e:
    print("ERROR:", e)

try:
    bank.transfer("S001", "C001", -1000)
except BankError as e:
    print("ERROR:", e)

try:
    bank.open_account("Savings", "S002", "Minh", 40000)
except BankError as e:
    print("ERROR:", e)


# ==================================
# TEST 8: REPORT
# ==================================
print("\n===== TEST 8: BANK REPORT =====")

print(bank.report())
