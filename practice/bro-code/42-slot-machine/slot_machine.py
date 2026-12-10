# slot machine program !!!

# import random
# import time

# bet = 0
# balance = 100
# options = ['✨','💎','🧸','💸']
# result = []

# def spin():
#     result.clear()
#     for ch in range(3):
#         spin = random.choice(options)
#         result.append(spin)
#     time.sleep(0.5)
#     print(result[0], result[1], result[2])

# def win():
#     if result[0]==result[1]==result[2]:
#         if result[0]=='✨':
#             return bet+100
#         elif result[0]=='💎':
#             return bet+500
#         elif result[0]=='🧸':
#             return bet+150
#         elif result[0]=='💸':
#             return bet+1000
#     else:
#         print("You lost !!")
#         print(f"Your Balance: {balance}")
#         return 0

# def main():
#     global bet
#     global balance
#     while balance > 0:
#         try:
#             bet = int(input("Please enter your bet amount: "))
#         except ValueError:
#             print("Please enter number: ")
#             continue
#         if bet <= 0:
#             print("Invalid amount! try again")
#             continue
#         elif bet > balance:
#             print("Insufficient funds!")
#             continue

#         balance -= bet
#         spin()
#         prize = win()
#         if prize > 0:
#             print("You Won!", prize)
#             balance += prize
#     print("Game over!")

# main()
#-------------------------------------------------------------------------------------------------------------------------
