from trading_utils import calculate_risk, calculate_rr

position = calculate_risk(10000, 1, 20)
print(f"Position: {position} contracts")

rr_ratio = calculate_rr(5000, 4980, 5060)
print(f"Risk-Reward: {rr_ratio} rr")