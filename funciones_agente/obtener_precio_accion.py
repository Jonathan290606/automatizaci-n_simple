import yfinance as yf
from utils.sanitizar import sanitizar

COMPANY_TICKERS = {
    "microsoft": "MSFT",
    "apple": "AAPL",
    "google": "GOOGL",
    "alphabet": "GOOGL",
    "amazon": "AMZN",
    "tesla": "TSLA",
    "meta": "META",
    "facebook": "META",
    "netflix": "NFLX",
    "nvidia": "NVDA",
    "apple inc": "AAPL",
    "microsoft corp": "MSFT",
    "tesla motors": "TSLA",
}

def obtener_ticker(consulta_limpia):
    for nombre, ticker in COMPANY_TICKERS.items():
        if nombre in consulta_limpia:
            return ticker
    palabras = consulta_limpia.split()
    return palabras[-1].upper() if palabras else None

def obtener_precio_accion(driver, consulta):
    consulta_limpia = sanitizar(consulta)
    ticker_symbol = obtener_ticker(consulta_limpia)

    if not ticker_symbol:
        return "No pude identificar la empresa o ticker en tu consulta."

    try:
        accion = yf.Ticker(ticker_symbol)
        info = accion.info
        precio = info.get("currentPrice") or info.get("regularMarketPrice")
        divisa = info.get("currency", "USD")
        nombre = info.get("shortName") or ticker_symbol

        if precio is None:
            return f"No se encontró el precio para '{ticker_symbol}'."

        return f"El precio actual de {nombre} ({ticker_symbol}) es {precio:.2f} {divisa}."
    except Exception as e:
        return f"Ocurrió un error al consultar la acción '{ticker_symbol}': {e}"
