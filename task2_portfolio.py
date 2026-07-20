# def calculate_portfolio():
#     # 1. Hardcoded dictionary to define current stock prices
#     stock_prices = {
#         "AAPL": 180,   # Apple
#         "TSLA": 250,   # Tesla
#         "MSFT": 420,   # Microsoft
#         "AMZN": 175,   # Amazon
#         "NVDA": 850    # Nvidia
#     }
    
#     # Dictionary to store user's portfolio (Stock Name: Quantity)
#     user_portfolio = {}

#     print("====================================")
#     print("    STOCK PORTFOLIO TRACKER         ")
#     print("====================================\n")
    
#     print("Available Stocks and their Prices:")
#     for stock, price in stock_prices.items():
#         print(f"- {stock}: ${price}")
#     print("-" * 36)

#     # 2. Taking user inputs
#     while True:
#         stock_name = input("\nEnter Stock Name (or type 'done' to finish): ").upper().strip()
        
#         if stock_name == 'DONE':
#             break
            
#         # Validation: Check if the stock is available in our system
#         if stock_name not in stock_prices:
#             print("❌ This stock is not in our system. Please choose from the available list.")
#             continue
            
#         # Validation: Ensure valid integer quantity
#         try:
#             quantity = int(input(f"Enter quantity for {stock_name}: "))
#             if quantity <= 0:
#                 print("❌ Quantity must be greater than 0.")
#                 continue
#         except ValueError:
#             print("❌ Invalid input! Please enter a valid number for quantity.")
#             continue

#         # If stock already exists in portfolio, add to existing quantity, else create new entry
#         if stock_name in user_portfolio:
#             user_portfolio[stock_name] += quantity
#         else:
#             user_portfolio[stock_name] = quantity
            
#         print(f"✅ Added {quantity} shares of {stock_name} to your portfolio.")

#     # 3. Displaying results and calculating total investment
#     if not user_portfolio:
#         print("\nYour portfolio is empty. No data to display.")
#         return

#     print("\n" + "=" * 40)
#     print("          YOUR PORTFOLIO SUMMARY        ")
#     print("=" * 40)
#     print(f"{'Stock':<10}{'Quantity':<12}{'Price/Share':<15}{'Total Value':<10}")
#     print("-" * 50)

#     total_portfolio_value = 0
#     report_lines = [] # To save in the file later

#     for stock, qty in user_portfolio.items():
#         price = stock_prices[stock]
#         stock_total_value = qty * price
#         total_portfolio_value += stock_total_value
        
#         # Formatting data row
#         row_str = f"{stock:<10}{qty:<12}${price:<14}${stock_total_value:<10}"
#         print(row_str)
#         report_lines.append(row_str)

#     print("-" * 50)
#     summary_total = f"Total Portfolio Investment: ${total_portfolio_value}"
#     print(summary_total)
#     print("=" * 40)

#     # 4. Optional: Saving the result to a text file
#     save_choice = input("\nDo you want to save this summary to a text file? (yes/no): ").lower().strip()
#     if save_choice in ['yes', 'y']:
#         filename = "portfolio_summary.txt"
#         with open(filename, "w") as file:
#             file.write("========================================\n")
#             file.write("          STOCK PORTFOLIO SUMMARY       \n")
#             file.write("========================================\n")
#             file.write(f"{'Stock':<10}{'Quantity':<12}{'Price/Share':<15}{'Total Value':<10}\n")
#             file.write("-" * 50 + "\n")
#             for line in report_lines:
#                 file.write(line + "\n")
#             file.write("-" * 50 + "\n")
#             file.write(summary_total + "\n")
#             file.write("========================================\n")
#         print(f"💾 Success! Summary saved as '{filename}' inside your folder.")

# if __name__ == "__main__":
#     calculate_portfolio()



# Market rates dictionary
prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420,
    "AMZN": 175,
    "NVDA": 850
}

portfolio = {}

print("--- Stock Portfolio Tracker ---")
print("Available Stocks and Prices:")
for stock in prices:
    print(stock, ": $", prices[stock])
print("-----------------------------------")

# Input loop
while True:
    name = input("\nEnter stock name (or type 'exit' to finish): ").upper().strip()
    
    if name == "EXIT":
        break
        
    if name not in prices:
        print("Stock not found in market list. Try again.")
        continue
        
    qty = input("Enter quantity: ").strip()
    if not qty.isdigit() or int(qty) <= 0:
        print("Please enter a valid positive number.")
        continue
        
    qty = int(qty)
    
    # Adding to portfolio
    if name in portfolio:
        portfolio[name] = portfolio[name] + qty
    else:
        portfolio[name] = qty
        print("Added to portfolio.")

# Output Summary
if len(portfolio) > 0:
    print("\n--- Portfolio Summary ---")
    print("Stock\tQty\tPrice\tTotal")
    print("-----------------------------------")
    
    total_value = 0
    file_lines = []
    
    for item in portfolio:
        shares = portfolio[item]
        rate = prices[item]
        subtotal = shares * rate
        total_value = total_value + subtotal
        
        row = item + "\t" + str(shares) + "\t$" + str(rate) + "\t$" + str(subtotal)
        print(row)
        file_lines.append(row)
        
    print("-----------------------------------")
    print("Total Investment: $" + str(total_value))
    print("-----------------------------------")
    
    # File saving
    save = input("\nDo you want to save this to a text file? (y/n): ").lower().strip()
    if save == "y" or save == "yes":
        f = open("portfolio_summary.txt", "w")
        f.write("--- Stock Portfolio Summary ---\n")
        f.write("Stock\tQty\tPrice\tTotal\n")
        f.write("-----------------------------------\n")
        for line in file_lines:
            f.write(line + "\n")
        f.write("-----------------------------------\n")
        f.write("Total Investment: $" + str(total_value) + "\n")
        f.close()
        print("Saved to portfolio_summary.txt")
else:
    print("\nPortfolio is empty.")