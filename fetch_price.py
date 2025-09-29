import requests

def get_price(symbol="bitcoin"):
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={symbol}&vs_currencies=usd"
    r = requests.get(url).json()
    return r[symbol]["usd"]

if __name__ == "__main__":
    print("BTC Price: $", get_price("bitcoin"))
    print("ETH Price: $", get_price("ethereum"))

