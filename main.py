print("1.Check Balance")
print("2.Deposit")
print("3.Withdraw")
balance = 5000
choice=input("Enter your Choice: ")

if choice == "1":
    print(f"Your Balance is ₹{balance}")
elif choice == "2":
    deposit = float(input("Enter your deposit: "))
    deposit = balance + deposit
    print("Deposit successful!")
    print(f"Your new balance is ₹{deposit}")

elif choice =="3":
    withdraw = float(input("Enter your withdraw: "))
    if withdraw > balance:
        print("Insufficient Balance!")
    else:
        blance = balance - withdraw
        print("Withdraw successful!")
        print(f"Your new balance is ₹{blance}")
else:
    print("Invalid Choice!")




