print("Welcome to our bank...HDFC")

print("what would you like to do please choose 1,2,3,4")
print("Press-1 to check balance")
print("Press-2 to deposit amount")
print("Press-3 to withdraw amount")
balance=1000
show=True
balance = 1000
while True:
    if show:
        choice = int(input("Enter choice: "))

    if choice == 1:
        print("Balance:", balance)

    elif choice == 2:
        amount = int(input("Enter deposit amount: "))
        balance += amount
        print("Deposit successful",amount)

    elif choice == 3:
        amount = int(input("Enter withdraw amount: "))
        if amount <= balance:
            balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice")

    # Ask whether to show menu again
    again = input("\nShow menu again? (y/n): ").lower()
    if again == 'y':
        
        show = True
    else:
        show = False
