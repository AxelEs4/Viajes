import re
from datetime import datetime


def validar_correo(correo):
    patron = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.fullmatch(patron, (correo or "").strip()))


#validar que la contraseña tenga al menos 8 caracteres, una letra mayúscula, una letra minúscula y un número
def validar_contrasena(contrasena):
    if len(contrasena or "") < 8:
        return False
    elif not re.search(r"[A-Z]", contrasena):
        return False
    elif not re.search(r"[a-z]", contrasena):
        return False
    elif not re.search(r"\d", contrasena):
        return False
    return True


def validar_fecha(fecha):
    try:
        datetime.strptime(fecha, "%Y-%m-%d")
        return True
    except (TypeError, ValueError):
        return False


def validar_costo(costo):
    try:
        return float(costo) > 0
    except (TypeError, ValueError):
        return False

def validar_telefono(telefono):
    if len((telefono or "").strip()) == 8 and (telefono or "").strip().isdigit():
        return True
    return False