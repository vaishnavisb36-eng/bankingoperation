name=input("Enter Customer Name:")
balance=int(input("Enter initial balance:"))

deposit=int(input("Enter deposit amount:"))
balance=balance+deposit

withdrawal=int(input("Enter withdrawal amount:"))
if balance-withdrawal>=2000:
    balance=balance-withdrawal
    print("Withdrawal successfull !")
else:
    print("Minimum balance of Rs.2000 must be maintained")



print("Customer name:",name)
print("Updated balance:",balance)
