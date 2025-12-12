import requests
import time
import threading
from datetime import datetime

BOT_TOKEN = "8460716511:AAGoJ0X4L0EzG4AZD8TlJv9bYwIpeEwyUGs"
CHANNEL_ID = "@Crypto_TonPrice"

# أول 6 عملات مشهورة + TON + TRX
COINS = [
    ("BTCUSDT", "BTC"),
    ("ETHUSDT", "ETH"),
    ("BNBUSDT", "BNB"),
    ("SOLUSDT", "SOL"),
    ("XRPUSDT", "XRP"),
    ("DOGEUSDT", "DOGE"),
    ("TONUSDT", "TON"),
    ("TRXUSDT", "TRX")
]

def format_price(price):
    if price >= 1:
        return f"{price:,.2f}$"
    else:
        s = f"{price:.8f}".rstrip('0').rstrip('.') + "$"
        if '.' in s:
            int_part, dec_part = s.split('.')
            if len(dec_part) > 4:
                s = f"{price:.4f}".rstrip('0').rstrip('.') + "$"
        return s

def get_status(change):
    if change > 0:
        return f"🟢▲ +{change:.1f}%"
    elif change < 0:
        return f"🔴▼ {change:.1f}%"
    else:
        return "⚪️→ 0.0%"

def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    try:
        requests.post(url, data={"chat_id": CHANNEL_ID, "text": text})
    except Exception as e:
        print("Send error:", e)

def get_24h_data():
    try:
        res = requests.get("https://api.binance.com/api/v3/ticker/24hr")
        return {item["symbol"]: item for item in res.json() if item["symbol"] in [c[0] for c in COINS]}
    except Exception as e:
        print("Binance error:", e)
        return {}

def publish_price():
    while True:
        try:
            data = get_24h_data()
            now = datetime.utcnow().strftime('%H:%M UTC')
            
            msg = "💰 Crypto Pulse • Live Market Update\n\n"
            
            # المجموعات: أول 3، ثم 3، ثم 2
            groups = [(0, 3), (3, 6), (6, 8)]
            
            for start, end in groups:
                for i in range(start, end):
                    symbol, name = COINS[i]
                    if symbol in 
                        price = float(data[symbol]["lastPrice"])
                        change = float(data[symbol]["priceChangePercent"])
                        price_str = format_price(price)
                        status_str = get_status(change)
                        msg += f"💵 #{name} = {price_str:<12} {status_str}\n"
                
                if end < len(COINS):
                    msg += "──────────────\n"
            
            msg += "\n📈 USDT/IRT = 127,547T\n"
            msg += "🔗 @Crypto_TonPrice — Stay Ahead!"
            
            send_message(msg)
            print("✅ Published to Telegram")
        except Exception as e:
            print("Loop error:", e)
        
        time.sleep(300)  # كل 5 دقائق

threading.Thread(target=publish_price, daemon=True).start()

# لدعم Render (يجب وجود خادم ويب)
from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "✅ Crypto Bot is running on Render!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)