""""file=open('data.txt','r')
file.seek(0)
content=file.read()
print(content)


d=dict()
for line in file:
    line=line.strip()
    line=line.lower()
    words=line.split()
    for word in words:
        if word in d:
            d[word]=d[word]+1
        else:
            d[word]=1


for key in list(d.keys()):
    print(key,";",d[key])                


# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
from functools import reduce
s='hello world'
print(s.upper())
vovel="aeiou"
count=0
for i in s :
    if i in vovel:
        count+=1
print("Number of vovels are ",count)        

liss=[80,2,44,5,8,9]
liss=[80,2,44,5,8,9]
l1=[]
for i in range(len(liss)):
    l1.append(min(liss))
    liss.remove(min(liss))
print('Sorted list is ')    
print(l1)    

l2=[]
for i in range(len(liss)-1,-1,-1):
    l2.append(liss[i])
print(l2)    
    


def fact(n):
    if n ==0:
        return 1
    elif n==1:
        return 1
    else:
        return n * fact(n-1)
print("Factorial is ",fact(5))      


number= [1, 2, 3, 4, 5, 6]

even_number=list(filter(lambda x:x%2==0, number))

print('Even number',even_number)
square=list(map(lambda x:x**2, number))
print(square)

product = reduce(lambda x,y : x*y, number)
print('product is ',product)
# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
def main():
    try:
        numerator=int(input("Enter numerator "))
        denominator=int(input("Enter denominator "))
        if denominator==0:
            print("Zero division error : cant divide by zero ")
            return
        print(numerator/denominator)
    except ValueError:
        print('Error: Please enter a valid integer')
        
    

employees = [
    ("Alice", "HR"),
    ("Bob", "IT"),
    ("Charlie", "Finance"),
    ("David", "IT"),
    ("Eva", "HR")
]
dept_groups = {}

for name, dept in employees:
    if dept not in dept_groups:
        dept_groups[dept] = []
    dept_groups[dept].append(name)

for dept in dept_groups:
    print(f"{dept}: {', '.join(dept_groups[dept])}")


lis= [1, 2, 2, 3, 4, 4, 5]
print("List without duplicates is ",list(set(lis)))
main()


#Generator
n= int(input('Enter a number n , till which you want even numbers '))
lis=[i for i in range(0,n+1,2)]
print(lis)
    
"""
# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
class BankAccount:
    def __init__(self,account_number,balance=0):
        self.account_number=account_number
        self.balance=balance
    def display_balance(self):
        print("Your Current Balance is ",self.balance)
    def deposit(self,n):
        self.balance+=n
        print("Successfully Deposited")
        print("Balance:", self.balance)
    def withdraw(self,n):
        if n<= self.balance:
            self.balance-=n
            print('Successfull')
            print("Available balance is ", self.balance)
        else:
            print('Your Balance is low , you cat withdraw this amount')
            print('Balance',self.balance)
def main():       
    acc_number = input("Enter account number: ")
    initial_balance = float(input("Enter initial balance: "))
    obj1=BankAccount(acc_number,initial_balance)
    while True:
                    
        task=int(input('Enter 1 if you want to check Balance \n Enter 2 if you want to deposit cash \nEnter 3 if you want to Withdraw cash \nEnter 4 if you want to exit '))
        if task==1:
            obj1.display_balance()
        if task ==2:
            amount=int(input("Enter the amount you want to deposit"))
            if amount >0:
                obj1.deposit(amount)
            else:
                print("Enter a number greater then zero")
        elif task==3:
            amount=int(input("Enter the amount you want to withdraw"))
            if amount >0:
                BankAccount(obj1.withdraw(amount))
                
            else:
                print("Enter a number greater then zero")
        elif task==4:
            print('Exit')
            break
main()        