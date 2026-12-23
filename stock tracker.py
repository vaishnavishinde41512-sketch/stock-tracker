# Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 190,
    "MSFT": 420
}

portfolio = []
total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")

# Display available stocks
print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", "$", price)

# User input
n = int(input("\nHow many stocks do you want to enter? "))

for i in range(n):
    name = input("\nEnter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if name in stock_prices:
        price = stock_prices[name]
        investment = price * quantity

        total_investment += investment

        portfolio.append([name, quantity, price, investment])

        print("Investment:", investment)

    else:
        print("Stock not available!")

# Display portfolio
print("\n===== YOUR PORTFOLIO =====")

for item in portfolio:
    print("Stock:", item[0])
    print("Quantity:", item[1])
    print("Price:", item[2])
    print("Total:", item[3])
    print("-------------------")

print("\nTotal Investment = $", total_investment)

# Save result in CSV file
with open("portfolio.csv", "w") as file:
    file.write("Stock,Quantity,Price,Investment\n")

    for item in portfolio:
        file.write(",".join(map(str, item)) + "\n")

    file.write("Total Investment,,," + str(total_investment))

print("\nPortfolio saved successfully!")