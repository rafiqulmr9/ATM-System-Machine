# ========================================
#          ATM MACHINE SYSTEM
# ========================================

# Account Information
balance = 25000
correct_pin = "1234"
attempts = 0
max_attempts = 3

print("================================")
print("           WELCOME TO ATM       ")
print("       ATM Service Processing...")
print("================================")

# Step 1: PIN Verification

while attempts < max_attempts:

    pin = input("Enter Your PIN: ")

    if pin == correct_pin:
        print("\nPIN Correct! Welcome.")
        break

    else:
        attempts += 1
        remaining = max_attempts - attempts

        if remaining > 0:
            print(f"Wrong PIN! {remaining} attempts remaining.")
        else:
            print("Your card has been blocked ")

if attempts == max_attempts:
    print("ATM Session Terminated.")

else:

    # Step 2: Withdraw Money

    while True:

        print("\n================================")
        print("          ATM MENU")
        print("================================")
        print(f"Available Balance: Taka {balance}")

        amount = int(input("Enter Withdraw Amount: "))

        # Cancel Transaction
        if amount == 0:
            print("Transaction Cancelled.")
            break

        # Check Multiples of 500
        elif amount % 500 != 0:
            print("Invalid Amount! Enter multiples of 500.")

        # Maximum Withdrawal Limit
        elif amount > 20000:
            print("Maximum withdrawal limit is Taka 20,000.")

        # Balance Check
        elif amount > balance:
            print("Insufficient Balance!")

        else:

            # Step 3: Calculate Notes

            thousand_notes = amount // 1000
            remaining_amount = amount % 1000

            five_hundred_notes = remaining_amount // 500

            # Update Balance
            balance = balance - amount

            # Step 4: Print Receipt

            print("\n================================")
            print("          ATM RECEIPT")
            print("================================")

            print(f"Withdraw Amount : Taka {amount}")
            print(f"1000 Taka Notes : {thousand_notes}")
            print(f"500 Taka Notes  : {five_hundred_notes}")

            print("--------------------------------")
            print(f"Remaining Balance: Taka {balance}")
            print("================================")
            print("Thank You For Using ATM!")
          
        # Another Transaction
        again = input("\nWould you like to make another transaction?? (y/n):           ").lower()

        if again != "y":
            print("\nThank you. Goodbye!")
              
            
            break

            