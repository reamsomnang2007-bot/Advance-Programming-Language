amount_deposit = 50
year = 30
rate = (5.6 / 100)
total_balance = 0
print(f"{'Year':<8}{'Amount Deposit':<20}{'Interest':<10}{'Total Balance':<20}")
for i in range(year):
    amount_deposit = total_balance
    interest = total_balance * rate
    total_balance += amount_deposit + interest
    print(f"{(i + 1):<8}{amount_deposit:<20.2f}{interest:<10.2f}{total_balance:<20.2f}")