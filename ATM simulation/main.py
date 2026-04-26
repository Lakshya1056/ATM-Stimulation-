from menu import display_menu
from operations import check_balance, deposit_money, withdraw_money, get_statement

while True:
    display_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        print(f"Current Balance: ₹{check_balance()}")

    elif choice == "2":
        amount = float(input("Enter amount to deposit: ₹"))
        print(deposit_money(amount))

    elif choice == "3":
        amount = float(input("Enter amount to withdraw: ₹"))
        print(withdraw_money(amount))

    elif choice == "4":
        print("\nTransaction Statement:")
        statement = get_statement()
        if not statement:
            print("No transactions yet.")
        else:
            for t in statement:
                print("-", t)

    elif choice == "5":
        print("Thank you for using ATM!")
        break

    else:
        print("Invalid choice! Try again.")