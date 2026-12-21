def limpiar_monto(texto):
    """Convierte '$1,250.50' en el número 1250.5"""
    if texto is None:
        return None
    limpio = texto.replace("$", "").replace(",", "").strip()
    return float(limpio)
