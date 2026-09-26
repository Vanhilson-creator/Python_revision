def check_risk(account_balance, risk_percent, stop_distance):
    risk_amount = account_balance * (risk_percent / 100)
    position_size = risk_amount / stop_distance
    return position_size

if __name__ == "__main__":
    print("risk module loaded")