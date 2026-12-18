import requests
from selenium.webdriver.common.by import By

def obtener_clima(driver, consulta):
    # Limpia palabras de relleno para dejar solo la ciudad
    ciudad = consulta
    for palabra in ["clima", "temperatura", "actual", "en", "el", "la", "los", "las", "de", "cual", "es", "como", "esta"]:
        ciudad = ciudad.replace(f" {palabra} ", " ").replace(f"{palabra} ", " ")
    ciudad = ciudad.strip(" ?¿!¡")

    # 1. Intento principal con wttr.in
    try:
        url = f"https://wttr.in/{ciudad}?format=j1"
        resp = requests.get(url, timeout=8)
        if resp.status_code == 200:
            data = resp.json()
            actual = data["current_condition"][0]
            temp = actual["temp_C"]
            desc = actual.get("lang_es", [{}])[0].get("value") or actual["weatherDesc"][0]["value"]

            area = data.get("nearest_area", [{}])[0]
            nombre_ciudad = area.get("areaName", [{}])[0].get("value", ciudad.title())
            region = area.get("region", [{}])[0].get("value", "")
            pais = area.get("country", [{}])[0].get("value", "")

            ubicacion = nombre_ciudad
            if region:
                ubicacion += f", {region}"
            elif pais:
                ubicacion += f", {pais}"

            return f"{ubicacion}: {desc} con {temp}°C."
    except Exception:
        pass

    # 2. Respaldo con Selenium en Google
    try:
        driver.get(f"https://www.google.com/search?q=clima+{ciudad.replace(' ', '+')}")
        temperatura = driver.find_element(By.ID, "wob_tm").text
        loc = driver.find_element(By.CSS_SELECTOR, "div.wob_loc").text
        condicion = driver.find_element(By.ID, "wob_dc").text
        return f"{loc}: {condicion} con {temperatura}°C."
    except Exception:
        return "No se pudo obtener el clima en este momento. Intenta especificando mejor la ciudad."
