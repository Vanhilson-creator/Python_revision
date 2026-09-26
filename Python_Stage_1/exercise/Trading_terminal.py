# ---------- FUNCTIONS ----------

def get_menu_choice():

    while True:
        try:

            choice = int(input("Choose an option (1-4): "))

            if choice in range(1, 5):
              return choice

            print("Invalid option. Please choose 1-4.")
        except ValueError:
            print("Invalid option. Please choose 1-4.")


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



def greet(name):
    print("==============================")
    print(f"   TRADING TERMINAL — {name}")
    print("==============================")


def calculate_win_rate(wins, total_trades):
   if total_trades == 0:
       return 0

   win_rate = (wins/total_trades) * 100
   return win_rate


def check_risk(balance, risk_amount):
   if risk_amount <= 0:
       return "Rejected"
   if risk_amount > balance:
       return "Rejected"

   max_risk = balance * 0.02
   if risk_amount <= max_risk:
       return "Risk Approved"
   else:
       return "Rejected"


def session_summary(name, balance, trades):

    wins = 0
    losses = 0
    total_profit = 0
    total_loss = 0

    for trade in trades:

        if trade > 0:
            wins += 1
            total_profit += trade

        else:
            losses += 1
            total_loss += trade

    total_trades = len(trades)

    final_balance = balance + total_profit + total_loss

    win_rate = calculate_win_rate(wins, total_trades)
     
    if win_rate >= 70:
       rating = "Excellent session"
    elif win_rate >= 50:
       rating = "Decent session"
    else:
        rating = "Rough session, review your trades"

    summary = f"""
==============================
       SESSION REPORT
==============================

Trader: {name}

Starting Balance: ${balance:.2f}

Total Trades: {total_trades}

Wins: {wins}
Losses: {losses}

Total Profit: ${total_profit:.2f}
Total Loss: ${total_loss:.2f}

Final Balance: ${final_balance:.2f}

Win Rate: {win_rate:.2f}%

Rating: {rating}

==============================
"""

    return summary


def show_menu():
    print("1. Log a trade")
    print("2. View session report")
    print("3. Check risk")
    print("4. Exit")


# ---------- MAIN PROGRAM ----------

user_name = input("Name: ")
balance = get_float("Account Balance: $")
trades = []

greet(user_name)


while True:
    show_menu()
    choice = get_menu_choice()

# ---------- OPTION 1: LOG TRADE ----------

    if choice == 1:

        while True:
            
            trade_result = get_float("Log a trade: $")

            if trade_result == 0:
                print("Trade result cannot be zero")
                continue

            trades.append(trade_result)

            print("Trade logged")

            break

    # ---------- OPTION 2: SESSION REPORT ----------

    elif choice == 2:
        if len(trades) == 0:
            print("No trades logged yet")

        else:
            report = session_summary(
                user_name,
                balance,
                trades
            )

            print(report)

    # ---------- OPTION 3: CHECK RISK ----------

    elif choice == 3:
        risk = get_float("Risk Amount: $")

        percentage = check_risk(
            balance, 
            risk
        )

        print(percentage)
        
    # ---------- OPTION 4: EXIT ----------

    elif choice == 4:
        print(f"Goodbye {user_name}")

        break

    # ---------- INVALID OPTION ----------

    else:
        print("""Invalid option.
            Please choose 1-4
        """)










       
            
               
