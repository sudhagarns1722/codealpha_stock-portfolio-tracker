import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

portfolio_holdings = {
    'AAPL': {'Quantity': 10, 'Cost_Basis': 150.00},
    'MSFT': {'Quantity': 5, 'Cost_Basis': 280.00},
    'GOOGL': {'Quantity': 3, 'Cost_Basis': 1200.00},
    'TSLA': {'Quantity': 2, 'Cost_Basis': 700.00}
}

def get_current_price(ticker):
    """Fetches the latest closing price for a given ticker."""
    try:
        stock = yf.Ticker(ticker)

        current_price = stock.history(period='1d')['Close'].iloc[-1]
        return round(current_price, 2)
    except Exception as e:
        print(f"⚠️ Error fetching price for {ticker}: {e}")
        return None

def analyze_portfolio(holdings):
    """Calculates and analyzes the portfolio's performance."""
    portfolio_data = []
    
    for ticker, data in holdings.items():
        price = get_current_price(ticker)
        if price is not None:
            quantity = data['Quantity']
            cost_basis = data['Cost_Basis']
            
            current_value = round(price * quantity, 2)
            total_cost = round(cost_basis * quantity, 2)
            gain_loss = round(current_value - total_cost, 2)
            gain_loss_percent = round((gain_loss / total_cost) * 100, 2) if total_cost > 0 else 0
            
            portfolio_data.append({
                'Ticker': ticker,
                'Quantity': quantity,
                'Cost_Basis': cost_basis,
                'Current_Price': price,
                'Total_Cost': total_cost,
                'Current_Value': current_value,
                'Gain/Loss ($)': gain_loss,
                'Gain/Loss (%)': f"{gain_loss_percent}%"
            })

    df = pd.DataFrame(portfolio_data)
    
    total_market_value = df['Current_Value'].sum()
    total_invested = df['Total_Cost'].sum()
    total_gain_loss = total_market_value - total_invested
    
    df['Allocation (%)'] = round((df['Current_Value'] / total_market_value) * 100, 2)

    return df, total_market_value, total_invested, total_gain_loss

def display_results(df, total_value, total_invested, total_gain_loss):
    """Prints the portfolio summary and creates a visualization."""
    
    print("="*60)
    print("📈 **Stock Portfolio Tracker Report**")
    print("="*60)
    
    print("\n**1. Detailed Holdings Performance**")
    print(df.to_string(index=False))
    
    print("\n" + "-"*60)
    print(f"**2. Portfolio Summary**")
    print(f"Total Invested (Cost Basis): ${total_invested:,.2f}")
    print(f"Total Current Market Value:  ${total_value:,.2f}")
    print(f"Total Portfolio Gain/Loss:   ${total_gain_loss:,.2f}")
    print(f"Portfolio Return:            {round((total_gain_loss / total_invested) * 100, 2)}%")
    print("-"*60)
    
    plt.figure(figsize=(10, 7))
    plt.pie(
        df['Allocation (%)'], 
        labels=df['Ticker'] + ' (' + df['Allocation (%)'].astype(str) + '%)', 
        autopct='', # No automatic percentage in pie slices since we put it in the label
        startangle=90
    )
    plt.title('Portfolio Allocation by Current Market Value', fontsize=16)
    plt.show()

if __name__ == "__main__":
    df_portfolio, total_value, total_invested, total_gain_loss = analyze_portfolio(portfolio_holdings)
    display_results(df_portfolio, total_value, total_invested, total_gain_loss)