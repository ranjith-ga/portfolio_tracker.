stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130
}

total_investment = 0

print("📈 Stock Portfolio Tracker")

# Number of stocks user wants to enter
n = int(input("How many stocks do you want to add? "))

portfolio = {}

# Input stock details
for i in range(n):
    stock_name = input("Enter stock name (AAPL/TSLA/GOOG/AMZN): ").upper()
    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))
        investment = stock_prices[stock_name] * quantity
        total_investment += investment
        portfolio[stock_name] = quantity
        print(f"{stock_name} Investment = ${investment}")
    else:
        print("Stock not available!")

# Display total investment
print(f"\n📊 Total Investment Value = ${total_investment}")

# Save to text file
with open("portfolio.txt", "w", encoding="utf-8") as file:
    file.write("Stock Portfolio Summary\n")
    file.write("-------------------------\n")
    for stock, qty in portfolio.items():
        file.write(f"{stock} : {qty} shares\n")
    file.write(f"\nTotal Investment = ${total_investment}")

print("✅ Portfolio saved to portfolio.txt")
