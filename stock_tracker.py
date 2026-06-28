# Stock Portfolio Tracker

# Hardcoded stock prices dictionary
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 300,
    "AMZN": 140
}

portfolio = {}
total_investment = 0

print("Welcome to Stock Portfolio Tracker")
print("Available stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", price)

# User input
number_of_stocks = int(input("\nHow many stocks do you want to add? "))

for i in range(number_of_stocks):
    stock_name = input("\nEnter stock name: ").upper()
    
    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))
        
        portfolio[stock_name] = quantity
        
        investment = stock_prices[stock_name] * quantity
        total_investment += investment
        
    else:
        print("Stock not available!")

# Display portfolio
print("\nYour Portfolio:")
for stock, quantity in portfolio.items():
    print(stock, "Quantity:", quantity,
          "Value:", stock_prices[stock] * quantity)

print("\nTotal Investment Value: $", total_investment)


# Optional: Save result to text file
save = input("\nDo you want to save the report? (yes/no): ").lower()

if save == "yes":
    file = open("portfolio_report.txt", "w")
    
    file.write("Stock Portfolio Report\n")
    file.write("----------------------\n")
    
    for stock, quantity in portfolio.items():
        file.write(
            f"{stock} Quantity: {quantity} Value: {stock_prices[stock] * quantity}\n"
        )
    
    file.write(f"\nTotal Investment: ${total_investment}")
    
    file.close()
    
    print("Report saved successfully!")
else:
    print("Thank you!")