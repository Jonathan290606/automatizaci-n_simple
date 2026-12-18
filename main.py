from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

from funciones_agente.obtener_clima import obtener_clima
from funciones_agente.obtener_precio_accion import obtener_precio_accion
from utils.sanitizar import sanitizar

# --- Configuración de Selenium ---
options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
options.add_argument("--disable-blink-features=AutomationControlled")

driver_path = ChromeDriverManager().install()
driver = webdriver.Chrome(service=Service(driver_path), options=options)

def procesar_input(user_input):
    texto = sanitizar(user_input)
    if "clima" in texto or "temperatura" in texto:
        return obtener_clima
    elif "precio" in texto or "accion" in texto or "valor" in texto:
        return obtener_precio_accion
    return None

print("Hola, soy tu asistente virtual con soporte para Selenium. ¿En qué puedo ayudarte hoy? (Escribe 'salir' para terminar)")

while True:
    try:
        user_input = input("---> ").strip()
        if not user_input:
            continue

        if sanitizar(user_input) in ["salir", "exit", "quit", "adios"]:
            print(">>> ¡Hasta luego!")
            break

        funcion_agente = procesar_input(user_input)

        if funcion_agente is None:
            print(">>> No entendí tu solicitud. Prueba preguntando por el clima o el precio de una acción.")
        else:
            input_sanitizado = sanitizar(user_input)
            respuesta = funcion_agente(driver, input_sanitizado)
            print(f">>> {respuesta}")

    except KeyboardInterrupt:
        print("\n>>> ¡Hasta luego!")
        break
    except Exception as e:
        print(f">>> Ocurrió un error inesperado: {e}")

driver.quit()
