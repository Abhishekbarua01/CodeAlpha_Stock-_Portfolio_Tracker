# ---------------------------------------
# Stock Portfolio Tracker
# ---------------------------------------

# Dictionary containing stock prices

stock_prices = {
    "ICICI": 1426,
    "SAGILITY": 40,
    "TATA_STEEL": 190,
    "Omaxe_Ltd.": 90.25
}


print("===== STOCK PORTFOLIO TRACKER =====\n")

print("Available Stocks and Prices:")
for stock, price in stock_prices.items():
    print(f"{stock} : ₹{price}")


print()

# Total investment value
total_value = 0

# Store portfolio details
portfolio = []

# Ask user how many different stocks they own
number_of_stocks = int(input("How many different stocks do you own? "))

print()

# Loop for stock details
for i in range(number_of_stocks):

    print(f"Stock {i+1}")

    stock_name = input("Enter Stock Name: ").upper()

    if stock_name in stock_prices:

        quantity = int(input("Enter Quantity: "))

        investment = stock_prices[stock_name] * quantity

        total_value += investment

        portfolio.append(
            f"{stock_name} | Quantity: {quantity} | Price: ₹{stock_prices[stock_name]} | Value: ₹{investment}"
        )


        print(f"Investment in {stock_name}: ₹{investment}")

    else:
        print("Stock not available.")

    print()


print("----------------------------------")
print(f"Total Portfolio Value = ₹{total_value}")
print("----------------------------------")


# Save result into a text file
save = input("\nDo you want to save the report? (yes/no): ").lower()

if save == "yes":

    file = open("portfolio_report.txt", "w")

    file.write("STOCK PORTFOLIO REPORT\n")
    file.write("=========================\n\n")


    for item in portfolio:
        file.write(item + "\n")


    file.write("\n")
    file.write(f"Total Portfolio Value = ₹{total_value}")

    file.close()

    print("Report saved successfully as 'portfolio_report.txt' ")

else:
    print("Report not saved.")
        
