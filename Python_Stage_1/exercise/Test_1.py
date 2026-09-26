name = input("Name: ")
balance = int(input("Account Balance: $"))

while balance <= 0:
    print("Invalid Blance!")
    balance = int(input("Enter a new balance: $"))

trades = [200, -150, 350, -80, 500, -420, 120, -200, 310, -90]

wins = 0
loses = 0
total_profit = 0
total_loss = 0

for trade in trades:
    if trade > 0:
        wins += 1
        total_profit += trade
    else:
        loses += 1
        total_loss += trade

total_trades = wins + loses
win_rate = (wins/total_trades)*100
final_balance = balance + (total_profit + total_loss)

print(f"""
Session Report For {name}:
Starting Balance: ${balance}
Wins: {wins}
Losses: {loses}
Total Profit: ${total_profit}
Total Loss: ${total_loss}
Final Balance: ${final_balance}
Win Rate:{win_rate}%
""")
if win_rate >= 70:
    print("Excellent Session")
elif win_rate >=50:
    print("Descent Session")
else:
    print("Rough Session, review your trades")


