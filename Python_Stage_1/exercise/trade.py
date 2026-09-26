trades = ["win", "loss", "win", "win", "loss", "win", "loss", "loss", "win", "win"]
wins = 0
losses = 0

for trade in trades:   
    if trade == "win":
        wins += 1
    elif trade == "loss":
        losses += 1
total_trades = wins + losses
win_percentage = (wins/total_trades)*100

print("Wins:", wins)
print("Losses:", losses)
print("Total trades:", total_trades)
print("Win Percentage:", win_percentage, "%")
