#banking program
# balance = 0
# is_running = True

# def show_balance():
#     print(f"Your balance is: {balance} ")

# def deposit(amt):
#     global balance
#     balance+=amt
#     print(balance)

# def withdraw(amt):
#     global balance

#     if amt > balance:
#         print("You can't withdraw more than balance ")
#     else:
#         balance -= amt
#         print(balance)

# def main():
#     global is_running
#     while is_running:
#         print("Banking program")
#         print("1. Show balance")
#         print("2. Deposit")
#         print("3. Withdraw")
#         print("4. Exit")

#         choice = int(input("Enter value (1-4): "))

#         match choice:
#             case 1:
#                 show_balance()
#             case 2:
#                 amt = float(input("Enter amount to deposit: "))
#                 deposit(amt)
#             case 3:
#                 amt = float(input("Enter amout to withdraw: "))
#                 withdraw(amt)
#             case 4:
#                 print("THANK YOU! VISIT AGAIN")
#             case _:
#                 print("invalid")

# if __name__ == "__main__":
#     main()
#-------------------------------------------------------------------------------------------------------------------------
