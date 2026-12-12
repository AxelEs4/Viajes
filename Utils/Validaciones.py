import re
from datetime import date, datetime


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
        if isinstance(fecha, (date, datetime)):
            return True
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


def validar_destino(destino):
    if not destino.nombre or not destino.nombre.strip():
        raise ValueError("El nombre del destino es obligatorio")
    if not validar_costo(destino.costo_base):
        raise ValueError("El costo base debe ser mayor que cero")


def _normalizar_fecha(fecha):
    if isinstance(fecha, datetime):
        return fecha.date()
    if isinstance(fecha, date):
        return fecha
    if not validar_fecha(fecha):
        raise ValueError("Las fechas deben tener el formato AAAA-MM-DD")
    return datetime.strptime(fecha, "%Y-%m-%d").date()


def validar_fecha_no_pasada(fecha):
    fecha = _normalizar_fecha(fecha)
    if fecha < date.today():
        raise ValueError("La fecha no puede ser anterior a hoy")
    return fecha


def validar_paquete(paquete):
    if not paquete.nombre or not paquete.nombre.strip():
        raise ValueError("El nombre del paquete es obligatorio")
    fecha_inicio = _normalizar_fecha(paquete.fecha_inicio)
    fecha_fin = _normalizar_fecha(paquete.fecha_fin)
    if fecha_fin < fecha_inicio:
        raise ValueError("La fecha de término no puede ser anterior a la de inicio")
    try:
        cupos = int(paquete.cupos_disponibles)
    except (TypeError, ValueError):
        raise ValueError("La cantidad de cupos debe ser un número entero")
    if cupos < 0:
        raise ValueError("La cantidad de cupos no puede ser negativa")
    return fecha_inicio, fecha_fin, cupos


def validar_ids_destinos(destinos):
    ids = []
    for destino in (destinos or []):
        if isinstance(destino, dict):
            id_destino = destino.get("id_destino", destino.get("destino_id"))
        else:
            id_destino = getattr(
                destino, "destino_id", getattr(destino, "id_destino", destino)
            )
        try:
            id_destino = int(id_destino)
        except (TypeError, ValueError):
            raise ValueError("Cada destino debe tener un identificador válido")
        if id_destino < 1:
            raise ValueError("Cada destino debe tener un identificador válido")
        if id_destino not in ids:
            ids.append(id_destino)
    if len(ids) < 2:
        raise ValueError("El paquete debe incluir al menos dos destinos distintos")
    return ids


def validar_estado_reserva(estado):
    estado = str(estado or "CONFIRMADA").strip().upper()
    if estado not in {"CONFIRMADA", "CANCELADA"}:
        raise ValueError("El estado debe ser CONFIRMADA o CANCELADA")
    return estado


def validar_cantidad_personas(cantidad):
    try:
        cantidad = int(cantidad)
    except (TypeError, ValueError):
        raise ValueError("La cantidad de personas debe ser un número entero")
    if cantidad < 1:
        raise ValueError("La cantidad de personas debe ser mayor que cero")
    return cantidad


def validar_destino_disponible(disponible):
    if not disponible:
        raise ValueError("El destino no existe o no está disponible")


def validar_destinos_disponibles(destinos, cantidad_esperada):
    if len(destinos) != cantidad_esperada:
        raise ValueError("Uno o más destinos no existen")
    if any(not destino["disponible"] for destino in destinos):
        raise ValueError("Todos los destinos del paquete deben estar disponibles")


def validar_paquete_encontrado(paquete):
    if paquete is None:
        raise ValueError("El paquete turístico no existe")


def validar_cupos_disponibles(disponibles, solicitados):
    if disponibles < solicitados:
        raise ValueError("No hay suficientes cupos disponibles")


def validar_cupos_no_negativos(cupos):
    if cupos < 0:
        raise ValueError("La cantidad de cupos no puede ser negativa")

def validar_nombre(nombre):
    texto = (nombre or "").strip()
    if not texto or not all(parte.isalpha() for parte in texto.split()):
        raise ValueError("El nombre debe contener solo letras y espacios")