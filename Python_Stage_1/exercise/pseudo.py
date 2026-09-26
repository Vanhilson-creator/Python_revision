# ==============================
# TRADING TERMINAL
# ==============================


# ---------- FUNCTIONS ----------

def greet():
    print("==============================")
    print("   TRADING TERMINAL — Blessing")
    print("==============================")

    name = input("Enter trader name: ")

    while True:
        try:
            balance = float(input("Enter account balance: $"))

            if balance <= 0:
                print("Balance must be greater than 0.")
            else:
                break

        except ValueError:
            print("Please enter a valid number.")

    return name, balance


def calculate_win_rate(wins, total_trades):
    if total_trades == 0:
        return 0

    win_rate = (wins / total_trades) * 100

    return win_rate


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

==============================
"""

    return summary


def check_risk(balance, risk_amount):

    if risk_amount <= 0:
        return "Rejected"

    if risk_amount > balance:
        return "Rejected"

    # Risk limit = 2% of account balance
    max_risk = balance * 0.02

    if risk_amount <= max_risk:
        return "Approved"

    else:
        return "Rejected"


# ---------- MAIN PROGRAM ----------

greet_name, account_balance = greet()

trader_name = greet_name

trades = []


while True:

    print()
    print("==============================")
    print(f"   TRADING TERMINAL — {trader_name}")
    print("==============================")
    print("1. Log a trade")
    print("2. View session report")
    print("3. Check risk")
    print("4. Exit")

    choice = input("Choose an option: ")

    # ---------- OPTION 1: LOG TRADE ----------

    if choice == "1":

        while True:

            try:
                trade_result = float(
                    input("Enter trade result in dollars: $")
                )

                if trade_result == 0:
                    print("Trade result cannot be zero.")
                    continue

                trades.append(trade_result)

                print("Trade logged.")

                break

            except ValueError:
                print("Please enter a valid number.")


    # ---------- OPTION 2: SESSION REPORT ----------

    elif choice == "2":

        if len(trades) == 0:
            print("No trades logged yet.")

        else:
            report = session_summary(
                trader_name,
                account_balance,
                trades
            )

            print(report)


    # ---------- OPTION 3: CHECK RISK ----------

    elif choice == "3":

        while True:

            try:
                risk_amount = float(
                    input("Enter risk amount: $")
                )

                if risk_amount <= 0:
                    print("Risk amount must be greater than 0.")
                    continue

                break

            except ValueError:
                print("Please enter a valid number.")

        risk_result = check_risk(
            account_balance,
            risk_amount
        )

        print(risk_result)


    # ---------- OPTION 4: EXIT ----------

    elif choice == "4":

        print(f"Goodbye {trader_name}. Session ended.")

        break


    # ---------- INVALID OPTION ----------

    else:

        print("Invalid option. Please choose 1-4.")