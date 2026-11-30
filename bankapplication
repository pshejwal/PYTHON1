#banking application using if,elif and while
Balance = 10000
isRunning = True

while isRunning:
    print('1. Deposit')
    print('2. Withdraw')
    print('3. Show Balance')
    print('4. Exit')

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

    elif choice == 4:
        isRunning = False

    else:
        print('Invalid choice!')