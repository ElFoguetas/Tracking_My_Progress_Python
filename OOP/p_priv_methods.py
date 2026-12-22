class BankAccount:
    MIN_BALANCE = 100
    
    def __init__(self, owner, balance = 0):
        self.owner = owner
        self._balance = balance
        
    def deposit(self, amount):
        if self._is_valid_amount(amount):
            self._balance += amount
            self.__log_transaction_method("deposit", amount)
        else:
            print("Deposit amount must be positive")
            
    def _is_valid_amount(self, amount): # This is a protected Method
        return amount > 0
    
    def __log_transaction_method(self, transaction_type, amount): # This is a private method
        print(f"Logging {transaction_type} of ${amount}. New balance: ${self._balance}")

    @staticmethod
    def is_valid_interest_rate(rate):
        return 0 <= rate <= 5
    
account = BankAccount("Foguetas", 500)
account.deposit(200)

print(BankAccount.is_valid_interest_rate(3))