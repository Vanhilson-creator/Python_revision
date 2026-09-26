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

    final_balance = balance + total_profit + total_loss

    summary = f"""
Session Report for {name}:
Starting Balance: ${balance}
Wins: {wins}
Losses: {losses}
Total Profit: ${total_profit}
Total Loss: ${total_loss}
Final Balance: ${final_balance}
"""

    return summary


trades = [200, -150, 350, -80, 500, -420, 120, -200, 310, -90]

result = session_summary("Asamoah", 50000, trades)

print(result)