principal = float(input("Enter Principal Amount: "))
rate = float(input("Enter Interest Rate: "))
years = float(input("Enter Number of Years: "))

simple_interest = (principal * rate * years) / 100

maturity_amount = principal + simple_interest

print("\nPrincipal Amount: ₹{:,.2f}".format(principal))
print("Interest Rate: {:g}%".format(rate))
print("Number of Years: {:g}".format(years))
print("Simple Interest: ₹{:,.2f}".format(simple_interest))
print("Maturity Amount: ₹{:,.2f}".format(maturity_amount))
