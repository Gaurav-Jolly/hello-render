from flask import Flask, jsonify
import yfinance as yf

app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello Render"

@app.route("/stock/<ticker>")
def stock(ticker):
    info = yf.Ticker(ticker).info
    if not info or info.get("regularMarketPrice") is None:
        return jsonify({"error": f"no data found for ticker '{ticker}'"}), 404

    return jsonify({
        "symbol": info.get("symbol"),
        "name": info.get("shortName"),
        "price": info.get("regularMarketPrice"),
        "previousClose": info.get("previousClose"),
        "dayHigh": info.get("dayHigh"),
        "dayLow": info.get("dayLow"),
        "volume": info.get("volume"),
        "currency": info.get("currency"),
    })

if __name__ == "__main__":
    app.run(debug=True)
