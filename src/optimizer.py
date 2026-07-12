import pandas as pd
import numpy as np

def calculate_indicators(df):
    """
    Computes standard SMA and RSI metrics on stock historical dataframe.
    """
    # 20-day Simple Moving Average
    df['SMA_20'] = df['Close'].rolling(window=20).mean()
    
    # 14-day Relative Strength Index (RSI)
    delta = df['Close'].diff()
    gain = delta.where(delta > 0, 0.0)
    loss = -delta.where(delta < 0, 0.0)
    
    avg_gain = gain.rolling(window=14).mean()
    avg_loss = loss.rolling(window=14).mean()
    
    # Avoid zero division
    rs = avg_gain / (avg_loss + 1e-9)
    df['RSI_14'] = 100 - (100 / (1 + rs))
    
    return df

def optimize_portfolio(returns, num_portfolios=1000):
    """
    Simulates random portfolio allocations to find the optimal Sharpe Ratio.
    """
    results = np.zeros((3, num_portfolios))
    weights_record = []
    
    mean_daily_returns = returns.mean()
    cov_matrix = returns.cov()
    
    for i in range(num_portfolios):
        weights = np.random.random(len(returns.columns))
        weights /= np.sum(weights)
        weights_record.append(weights)
        
        portfolio_return = np.sum(mean_daily_returns * weights) * 252
        portfolio_std_dev = np.sqrt(np.dot(weights.T, np.dot(cov_matrix * 252, weights)))
        
        # Risk-free rate assumed at 2%
        sharpe_ratio = (portfolio_return - 0.02) / portfolio_std_dev
        results[0, i] = portfolio_return
        results[1, i] = portfolio_std_dev
        results[2, i] = sharpe_ratio
        
    max_sharpe_idx = np.argmax(results[2])
    return results[:, max_sharpe_idx], weights_record[max_sharpe_idx]

if __name__ == '__main__':
    print("stockP Optimization Module Loaded.")
