import yfinance as yf
from utils.sanitizar import sanitizar

COMPANY_TICKERS = {
    "microsoft": ("Microsoft", "MSFT"),
    "apple": ("Apple", "AAPL"),
    "google": ("Google", "GOOGL"),
    "alphabet": ("Alphabet", "GOOGL"),
    "amazon": ("Amazon", "AMZN"),
    "tesla": ("Tesla, Inc.", "TSLA"),
    "meta": ("Meta", "META"),
    "facebook": ("Meta", "META"),
    "netflix": ("Netflix", "NFLX"),
    "nvidia": ("NVIDIA", "NVDA"),
    "apple inc": ("Apple", "AAPL"),
    "microsoft corp": ("Microsoft", "MSFT"),
    "tesla motors": ("Tesla, Inc.", "TSLA"),
}

def obtener_empresa_y_ticker(consulta_limpia):
    for nombre, (display, ticker) in COMPANY_TICKERS.items():
        if nombre in consulta_limpia:
            return display, ticker
    palabras = consulta_limpia.split()
    if palabras:
        t = palabras[-1].upper()
        return t, t
    return None, None

def obtener_precio_accion(driver, consulta):
    consulta_limpia = sanitizar(consulta)
    nombre_display, ticker_symbol = obtener_empresa_y_ticker(consulta_limpia)

    if not ticker_symbol:
        return "No pude identificar la empresa o ticker en tu consulta."

    try:
        accion = yf.Ticker(ticker_symbol)
        info = accion.info
        precio = info.get("currentPrice") or info.get("regularMarketPrice")
        divisa = info.get("currency", "USD")

        if precio is None:
            return f"No se encontró el precio para '{ticker_symbol}'."

        # Convertir a MXN si viene en USD
        if divisa == "USD":
            fx = yf.Ticker("USDMXN=X").info
            tipo_cambio = fx.get("regularMarketPrice") or fx.get("previousClose") or 20.0
            precio_mxn = precio * tipo_cambio
        else:
            precio_mxn = precio

        return f"{nombre_display} [BMV: {ticker_symbol}]  ${precio_mxn:,.2f} MXN."
    except Exception as e:
        return f"Ocurrió un error al consultar la acción '{ticker_symbol}': {e}"
