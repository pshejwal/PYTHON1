'''
age=int(input('Enter your age:'))
criteria_age=20
if(age>=criteria_age):
    print('Eligible for voting')
else:
    print('Not eligible')
    '''

#withdraw money
'''
min_bal=5000
balance=8000
withdraw_amt = int(input('Enter amount to be withdrawn: '))
if withdraw_amt>balance:
    print('Insufficient balance..!!')
elif balance-withdraw_amt<min_bal:
    print('Minimum balance limit should be satisfied')
else:
    balance=balance-withdraw_amt
    print('Withdraw successfull')
    print('Remaining balance',balance)
    '''

#arithmetic operations
'''
a=10
b=20

print('1.Addition')
print('2.subtraction')
print('3.Multiplication')
print('4.Division')

choice=int(input('Enter your choice:'))
if choice==1:
    print('addition',a+b)
elif choice==2:
    print('subtraction',a-b)
elif choice==3:
    print('Multiplication',a*b)
elif choice==4:
    print('Division',a/b)
else:
    print("Invalid choice..!")
    '''

'''
Balance = 10000

print('1. Deposit')
print('2. Withdraw')
print('3. Show Balance')

choice = int(input('Enter your choice: '))

if choice == 1:
    deposit = int(input('Enter amount to deposit: '))
    Balance = Balance + deposit
    print('Amount deposited successfully!')
    print('Available Balance:', Balance)

elif choice == 2:
    withdraw = int(input('Enter amount to withdraw: '))

    if withdraw <= Balance:
        Balance = Balance - withdraw
        print('Withdrawal successful!')
        print('Available Balance:', Balance)
    else:
        print('Insufficient balance!')

elif choice == 3:
    print('Your current balance is:', Balance)

else:
    print('Invalid choice!')
'''

#menu based programming

Balance = 10000
isRunning=True
while isRunning:
print('1. Deposit')
print('2. Withdraw')
print('3. Show Balance')
print('4.Exit')

choice = int(input('Enter your choice: '))

if choice == 1:
    deposit = int(input('Enter amount to deposit: '))
    Balance = Balance + deposit
    print('Amount deposited successfully!')
    print('Available Balance:', Balance)

elif choice == 2:
    withdraw = int(input('Enter amount to withdraw: '))

    if withdraw <= Balance:
        Balance = Balance - withdraw
        print('Withdrawal successful!')
        print('Available Balance:', Balance)
    else:
        print('Insufficient balance!')

elif choice == 3:
    print('Your current balance is:', Balance)
elif choice==4:
    
    isRunning=False
else:
    print('Invalid choice!')

