trades = []

while True:
    trade = int(input("Enter trade result (or 0 to stop): $"))
    if trade == 0:
        break
    trades.append(trade)

print(trades)

