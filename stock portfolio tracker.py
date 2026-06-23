import csv

def stock_portfolio_tracker():
    print("--- Welcome to the Stock Portfolio Tracker ---")
    
    # 1. Hardcoded dictionary to define stock prices
    stock_prices = {
        "AAPL": 180.00,
        "TSLA": 250.00,
        "MSFT": 420.00,
        "AMZN": 175.00,
        "NVDA": 875.00
    }
    
    portfolio = {}
    
    # 2. User inputs stock names and quantity
    print("\nAvailable stocks in our system:", list(stock_prices.keys()))
    print("Enter 'done' when you are finished adding stocks.\n")
    
    while True:
        symbol = input("Enter stock symbol (e.g., AAPL): ").strip().upper()
        
        if symbol == 'DONE':
            break
            
        if symbol not in stock_prices:
            print(f"Sorry, '{symbol}' is not in our system. Please try a valid stock.")
            continue
            
        try:
            quantity = int(input(f"Enter quantity for {symbol}: "))
            if quantity < 0:
                print("Quantity cannot be negative. Please enter a valid amount.")
                continue
        except ValueError:
            print("Invalid input! Please enter a whole number for quantity.")
            continue
            
        # Add or update quantity in portfolio
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print(f"Added {quantity} shares of {symbol}.\n")

    # 3. Calculate and display total investment value
    if not portfolio:
        print("\nYour portfolio is empty. No calculations to perform.")
        return

    print("\n" + "="*40)
    print(f"{'Stock':<10}{'Quantity':<10}{'Price ($)':<12}{'Total Value ($)':<15}")
    print("="*40)
    
    grand_total = 0.0
    portfolio_details = [] # Used later if saving to a file
    
    for symbol, qty in portfolio.items():
        price = stock_prices[symbol]
        total_value = qty * price
        grand_total += total_value
        
        print(f"{symbol:<10}{qty:<10}{price:<12.2f}{total_value:<15.2f}")
        portfolio_details.append([symbol, qty, price, total_value])
        
    print("="*40)
    print(f"Grand Total Investment: ${grand_total:,.2f}")
    print("="*40)

    # 4. Optional: Save the result in a .txt or .csv file
    save_choice = input("\nWould you like to save this portfolio? (csv/txt/no): ").strip().lower()
    
    if save_choice == 'csv':
        filename = "portfolio_summary.csv"
        with open(filename, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Stock Symbol", "Quantity", "Price ($)", "Total Value ($)"])
            writer.writerows(portfolio_details)
            writer.writerow([])
            writer.writerow(["Grand Total", "", "", f"${grand_total:,.2f}"])
        print(f"Successfully saved to {filename}!")
        
    elif save_choice == 'txt':
        filename = "portfolio_summary.txt"
        with open(filename, mode='w') as file:
            file.write("--- Portfolio Summary ---\n")
            for row in portfolio_details:
                file.write(f"Stock: {row[0]} | Qty: {row[1]} | Price: ${row[2]:.2f} | Value: ${row[3]:.2f}\n")
            file.write(f"\nGrand Total Investment: ${grand_total:,.2f}\n")
        print(f"Successfully saved to {filename}!")
        
    else:
        print("Portfolio not saved. Thank you for using the tracker!")

if __name__ == "__main__":
    stock_portfolio_tracker()