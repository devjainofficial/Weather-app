rates = {
    "USD": 83.2,   # 1 USD = 83.2 INR
    "EUR": 90.5,   # 1 EUR = 90.5 INR
    "INR": 1
}

def convert_currency(amount, from_currency, to_currency):
    in_inr = amount * rates[from_currency]
    return in_inr / rates[to_currency]

amount = float(input("Enter amount: "))
from_curr = input("From currency (USD/EUR/INR): ").upper()
to_curr = input("To currency (USD/EUR/INR): ").upper()

if from_curr in rates and to_curr in rates:
    result = convert_currency(amount, from_curr, to_curr)
    print(f"{amount} {from_curr} = {result:.2f} {to_curr}")
else:
    print("Invalid currency input.")
