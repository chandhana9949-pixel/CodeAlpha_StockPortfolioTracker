
# Stock Portfolio Tracker

# Step 1: Define stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "AMZN": 200,
    "MSFT": 300
}

# Step 2: Create an empty dictionary
portfolio = {}

# Step 3: Display available stocks
print("Welcome to Stock Portfolio Tracker!")
print("\nAvailable Stocks:")

for stock, price in stock_prices.items():
    print(stock, ":", price)

# Step 4: Get stock details from the user
while True:
    stock_name = input(
        "\nEnter stock name (or type 'done' to finish): "
    ).upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Invalid stock name! Please try again.")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Quantity must be greater than zero.")
        continue

    portfolio[stock_name] = (
        portfolio.get(stock_name, 0) + quantity
    )

# Step 5: Calculate total investment
total_investment = 0

print("\n----- Your Stock Portfolio -----")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity

    print(
        stock,
        "| Price:", price,
        "| Quantity:", quantity,
        "| Investment:", investment
    )

    total_investment += investment

# Step 6: Display total investment
print("\nTotal Investment:", total_investment)

print("\nThank you for using Stock Portfolio Tracker!")
