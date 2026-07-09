balance = 1000
while True:
    print("\n-----ATM Menu -----")
    print("1.  check Blance")
    print("2.  Deposit")
    print("3.  Withdrow")
    print("4.  Exit")
    print("5.  change pin")

    choice = input("enter your choice:")
    if choice =="1":
         print("Your balance is: , balance:")

    elif choice == "2":
         amount = int(input("Enter deposit amount:"))
         balance += amount
         print("Amount deposite succesfully!")
   
    elif choice == "3":
         amount = int(input("enter withdrawal amount:"))
         if amount <= balance:
            balance -= amount
            print("plaace collect your cash. ")
         else:
            print("insufficient balance!")
        
        
    elif choice == "4":
            print("Thank you for using ATM!")


    elif choice == "5":
          print("change pin!")
    break

else:
    print("invalid choice!")