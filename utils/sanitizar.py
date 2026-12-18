import unicodedata

def sanitizar(texto):
    """Limpia el texto: lo pasa a minúsculas y elimina tildes, diéresis y la ñ."""
    if not texto:
        return ""
    texto = texto.lower().strip()
    texto_normalizado = unicodedata.normalize("NFD", texto)
    texto_limpio = "".join(
        c for c in texto_normalizado if unicodedata.category(c) != "Mn"
    )
    return texto_limpio
