deposit = 50
rate = 0.03
monthly_rate = rate / 12
total_saving = 0
print (f"{'Month':<8}{'Deposit':<10}{'Interest':<10}{'Total Saving':<12}")
for i in range(12):
    interest = total_saving * monthly_rate
    total_saving += interest + deposit
    print (f"{(i + 1):<8}{deposit:<10}{interest:<10.2f}{total_saving:<12.2f}")
principal = total_saving * 12
print(f"Total Saving : {total_saving:<.2f}")
print(f"Principal : {principal:<.2f}")