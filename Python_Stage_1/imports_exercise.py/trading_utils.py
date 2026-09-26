def calculate_risk(account_balance, risk_percent, stop_distance):
    risk_amount = (risk_percent/100) * account_balance
    position_size = risk_amount / stop_distance
    return position_size


def calculate_rr(entry, stop, target):
    take_profit = target - entry
    stop_loss = entry - stop
    risk_reward = float(take_profit/stop_loss)
    return risk_reward


if __name__ == "__main__":
    print("risk module loaded")
