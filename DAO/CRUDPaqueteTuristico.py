from DAO.Conexion import Conexion
from DTO.PaqueteTuristico import PaqueteTuristico
from Utils.Validaciones import (
    validar_cantidad_personas,
    validar_destinos_disponibles,
    validar_fecha_no_pasada,
    validar_ids_destinos,
    validar_paquete,
)

host = "localhost"
user = "userempresa"
password = "Viajeav123@"
db = "viajesaventura"


def _costo_y_validar_destinos(con, ids_destinos):
    if not ids_destinos:
        return 0
    marcadores = ", ".join(["%s"] * len(ids_destinos))
    cursor = con.ejecuta_query(
        "SELECT id_destino, costo_base, disponible FROM destinos "
        "WHERE id_destino IN (" + marcadores + ")",
        tuple(ids_destinos),
    )
    destinos = cursor.fetchall()
    validar_destinos_disponibles(destinos, len(ids_destinos))
    return sum(float(destino["costo_base"]) for destino in destinos)


def _guardar_destinos(con, id_paquete, ids_destinos):
    con.ejecuta_query(
        "DELETE FROM paquete_destino WHERE id_paquete=%s",
        (id_paquete,),
    )
    for id_destino in ids_destinos:
        con.ejecuta_query(
            "INSERT INTO paquete_destino (id_paquete, id_destino) VALUES (%s, %s)",
            (id_paquete, id_destino),
        )


def _crear_paquete(con, fila):
    cursor = con.ejecuta_query(
        "SELECT id_destino FROM paquete_destino "
        "WHERE id_paquete=%s ORDER BY id_destino",
        (fila["id_paquete"],),
    )
    ids_destinos = [destino["id_destino"] for destino in cursor.fetchall()]
    return PaqueteTuristico(
        id_paquete=fila["id_paquete"],
        nombre=fila["nombre"],
        fecha_inicio=fila["fecha_inicio"],
        fecha_fin=fila["fecha_fin"],
        costo_total=fila["costo_total"],
        cupos_disponibles=fila["cupos_disponibles"],
        destinos=ids_destinos,
    )


def agregar(t):
    fecha_inicio, fecha_fin, cupos = validar_paquete(t)
    validar_fecha_no_pasada(fecha_inicio)
    validar_fecha_no_pasada(fecha_fin)
    ids_destinos = validar_ids_destinos(t.destinos)
    con = Conexion(host, user, password, db)
    try:
        costo_total = _costo_y_validar_destinos(con, ids_destinos)
        cursor = con.ejecuta_query(
            """
            INSERT INTO paquetes_turisticos
                (nombre, fecha_inicio, fecha_fin, costo_total, cupos_disponibles)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                t.nombre.strip(),
                fecha_inicio,
                fecha_fin,
                costo_total,
                cupos,
            ),
        )
        id_paquete = cursor.lastrowid
        for id_destino in ids_destinos:
            con.ejecuta_query(
                "INSERT INTO paquete_destino (id_paquete, id_destino) VALUES (%s, %s)",
                (id_paquete, id_destino),
            )
        con.commit()
        return True
    except Exception:
        con.rollback()
        raise
    finally:
        con.desconectar()


def modificar(t):
    fecha_inicio, fecha_fin, cupos = validar_paquete(t)
    validar_fecha_no_pasada(fecha_inicio)
    validar_fecha_no_pasada(fecha_fin)
    ids_destinos = validar_ids_destinos(t.destinos)
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT id_paquete FROM paquetes_turisticos WHERE id_paquete=%s",
            (t.id_paquete,),
        )
        if cursor.fetchone() is None:
            return False

        costo_total = _costo_y_validar_destinos(con, ids_destinos)
        con.ejecuta_query(
            """
            UPDATE paquetes_turisticos
            SET nombre=%s, fecha_inicio=%s, fecha_fin=%s,
                costo_total=%s, cupos_disponibles=%s
            WHERE id_paquete=%s
            """,
            (
                t.nombre.strip(),
                fecha_inicio,
                fecha_fin,
                costo_total,
                cupos,
                t.id_paquete,
            ),
        )
        _guardar_destinos(con, t.id_paquete, ids_destinos)
        con.commit()
        return True
    except Exception:
        con.rollback()
        raise
    finally:
        con.desconectar()


def eliminar(t):
    id_paquete = t if isinstance(t, int) else getattr(t, "id_paquete", t)
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "DELETE FROM paquetes_turisticos WHERE id_paquete=%s",
            (id_paquete,),
        )
        con.commit()
        return cursor.rowcount > 0
    except Exception:
        con.rollback()
        raise
    finally:
        con.desconectar()


def consultar(t):
    id_paquete = t if isinstance(t, int) else getattr(t, "id_paquete", t)
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT * FROM paquetes_turisticos WHERE id_paquete=%s",
            (id_paquete,),
        )
        fila = cursor.fetchone()
        return _crear_paquete(con, fila) if fila else None
    finally:
        con.desconectar()


def buscar_por_id(id_paquete):
    return consultar(id_paquete)


def consultar_todos():
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT * FROM paquetes_turisticos ORDER BY id_paquete"
        )
        return [_crear_paquete(con, fila) for fila in cursor.fetchall()]
    finally:
        con.desconectar()


def consultar_disponibles(cantidad_personas=1):
    cantidad = validar_cantidad_personas(cantidad_personas)
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            """
            SELECT * FROM paquetes_turisticos
            WHERE cupos_disponibles >= %s
              AND fecha_inicio >= CURRENT_DATE()
            ORDER BY fecha_inicio, id_paquete
            """,
            (cantidad,),
        )
        return [_crear_paquete(con, fila) for fila in cursor.fetchall()]
    finally:
        con.desconectar()