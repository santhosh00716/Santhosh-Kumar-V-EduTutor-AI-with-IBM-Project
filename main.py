import time
import pandas as pd
from tracker import CryptoTracker

tracker = CryptoTracker()

coins = ["bitcoin", "ethereum", "dogecoin"]

def display_prices():
    data = tracker.get_price(coins)

    print("\n================ CRYPTO TRACKER ================")
    for coin in coins:
        price = data[coin]["usd"]
        change = round(data[coin]["usd_24h_change"], 2)
        print(f"{coin.capitalize():10}  Price: ${price}   24h Change: {change}%")
    print("================================================")

def save_to_csv():
    data = tracker.get_price(coins)
    df = pd.DataFrame(data).T
    df.to_csv("crypto_prices.csv")
    print("Saved to crypto_prices.csv")

while True:
    display_prices()
    save_to_csv()
    time.sleep(10)
