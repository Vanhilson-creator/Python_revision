# number1 = input("write a number ")
# number2 = input("write a number ")
# number1 = int(number1)
# number2 = int(number2)
# print (number1 + number2)

# def greet(name):
#     print("==============================")
#     print(f"  -- TRADING TERMINAL -- ")
#     print("==============================")

#     name = input("Enter trader name: ")

#     while True:
#         try:
#             balance = float(input("Enter account balance: $"))

#             if balance <= 0:
#                 print("Balance must be greater than 0.")
#             else:
#                 break

#         except ValueError:
#             print("Please enter a valid number.")

#     return name, balance


# while True:
#     try:
#         balance = float(input("Balance: $"))
#         if balance <= 0:
#             print("Balance must be greater than 0.")
#             continue
#         break
#     except ValueError:
#         print("Please enter a valid number.")


# try:
#     balance = float(input("Balance: $"))
# except ValueError:
#     print("Invalid input.")
# else:
#     print(f"Balance set to ${balance}.")  # only runs if no error


def check_risk(balance, risk_amount):
    if risk_amount <= 0:
        raise ValueError("Risk amount must be positive.")
    if risk_amount > balance:
        raise ValueError("Risk cannot exceed account balance.")


try:
    check_risk(50000, 55000)
except ValueError as e:
    print(f"Error: {e}")   # Error: Risk amount must be positive.    



def get_float(prompt):

    while True:

        try:
            number = float(input(prompt))

            if number > 0:
                return number

            else:
               print("Enter a positive number.")

        except ValueError:
            print("Enter a valid number.")


number = get_float("Enter a number: ")

print(f"You entered: {number}")


def get_menu_choice():

    while True:
        try:

            choice = int(input("Choose an option (1-4): "))

            if choice in range(1, 5):
              return choice

            print("Invalid option. Please choose 1-4.")
        except ValueError:
            print("Invalid option. Please choose 1-4.")


choice = get_menu_choice()

print(f"You selected: {choice}")