class BankAccount:
    def __init__(self,owner,password,balance=0):
        self.owner=owner
        self.__password=password #privte
        self._balance=balance #protected
    def deposit(self,amount):
        self._balance=self._balance+amount
        print(amount,"deposited to your account")
    def get_balance(self):                  # getter
        return self._balance
    def __check_password( self,password):
        if self.__password==password:
         return True
        else:
            return False
    def widdraw(self,amount,password):
        if (amount>self._balance):
            print("Insufficient balance")
        else:
            if self.__check_password(password)==password:
               print(self.__password)
               self._balance=self._balance-amount
               print(amount,"has been debited from your account")
            else:
                print("Invalid password")
acc_01=BankAccount("john doe","john@001",5000)
# acc_01.widdraw(1000,"john@001")
# print(acc_01._balance)
#print(acc_01.__check_password("hiwiwiw"))
# # print(acc_01.__password)
# # acc_01.widdraw(1000,"iuuhcg")
print(acc_01.get_balance())