from abc import abstractclassmethod, ABC

class Account(ABC): #absract class
    def __init__(self, owner, balance):
        self.owner=owner
        self.__balance=balance #private variable encapsulated

    @abstractclassmethod
    def withdraw(self, amount): #abstract method
        pass
    
    def show_balance(self):
        print(f'{self.owner} balance {self.__balance}')
    
    def _update_balance(self, amount):#protected method
        self.amount= amount
        self.__balance = self.__balance + self.amount
        print(f'{self.owner} updated balance {self.__balance}')

class SavingAccount(Account):
    def __init__(self,owner,balance,interest_rate):
        super().__init__(owner,balance) #calling parent constractor
        self.interest_rate = interest_rate #refers to the current object
    
    def withdraw(self, amount):
        self._update_balance(-amount)
        print(f'{self.owner} withdrws {self.amount}')
        

acc1= SavingAccount("Amrita",1000,5)
acc1.withdraw(200) 
acc1.show_balance()
acc1._update_balance(500)
acc1.show_balance 