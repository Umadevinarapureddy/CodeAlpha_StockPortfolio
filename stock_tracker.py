stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 180
}

portfolio = {}

print("===== STOCK PORTFOLIO TRACKER =====")

while True:
    stock = input("\nEnter stock name (or type 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available.")
        print("Available stocks:", ", ".join(stock_prices.keys()))
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than 0.")
            continue

        portfolio[stock] = portfolio.get(stock, 0) + quantity

    except ValueError:
        print("Please enter a valid number.")

print("\n===== PORTFOLIO SUMMARY =====")

total_investment = 0

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    value = price * quantity

    print(
        stock,
        "Quantity:", quantity,
        "Price:", price,
        "Value:", value
    )

    total_investment += value

print("\nTotal Investment:", total_investment)