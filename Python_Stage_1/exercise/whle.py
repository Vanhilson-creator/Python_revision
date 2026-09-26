account = int(input("Account Balance: $"))
risk = int(input("Risk Amount: $"))
allowed_risk = account*0.02

while risk > allowed_risk:
    print("Warning: Your risk is more than 2% of your account balance")
    risk = int(input("Enter a new risk amount: $"))

print("Risk Approved.")