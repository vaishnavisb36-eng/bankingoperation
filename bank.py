name=input("Enter Customer Name:")
balance=int(input("Enter initial balance:"))

deposit=int(input("Enter deposit amount:"))
balance=balance+deposit

withdrawal=int(input("Enter withdrawal amount:"))
balance=balance-withdrawal

print("Customer name:",name)
print("Updated balance:",balance)
