# stockP
**Intelligent Financial Analytics & Portfolio Optimizer**

`stockP` is a data-driven financial analysis engine and portfolio tracker. It aggregates market metrics, computes core technical indicators (SMA, EMA, RSI, MACD), and runs modern portfolio optimization algorithms (such as the Sharpe Ratio / Markowitz Mean-Variance Optimization) to advise users on asset allocation.

---

## 🛠️ Technology Stack
*   **Core Engine**: Python 3.10+
*   **Data Manipulation**: Pandas, NumPy
*   **Quantitative Analytics**: Scipy, Statsmodels
*   **Database**: Firebase Firestore (for storing portfolios and user watchlists)
*   **Web Dashboard**: React, Tailwind CSS, Recharts (for charting metrics)

---

## 🌟 Core Features

1.  **Technical Indicator Pipeline**: Computes 14-day RSI, MACD Signal-Crosses, and moving average crossovers automatically upon retrieving stock tickers.
2.  **Portfolio Asset Allocation**: Runs simulated annealing or gradient descent to maximize Sharpe ratio based on historical covariance matrix.
3.  **Real-Time Watchlist Sync**: Real-time Firestore document updates push price alerts to the web dashboard.
4.  **Transaction Safety Logs**: Logs capital allocation entries, calculating transaction fees and cash adjustments with complete arithmetic precision.

---

## 📐 Algorithmic Structure

The primary quantitative engine calculates indicator matrices using vectorization:

```python
# Core indicator snippet
def calculate_rsi(data, window=14):
    delta = data['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
    
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    return rsi
```

---

## 🚀 Getting Started

### Prerequisites
*   Python 3.10+
*   pip package manager

### Installation
1.  Clone the repository:
    ```bash
    git clone https://github.com/VipulChobisa_AIOps/stockP.git
    ```
2.  Install dependencies:
    ```bash
    pip install pandas numpy scipy firebase-admin
    ```
3.  Add your Firebase credentials config to `credentials.json`.
4.  Run the CLI calculator:
    ```bash
    python src/optimizer.py --ticker AAPL MSFT GOOG --period 1y
    ```
