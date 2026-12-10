from DAO.Conexion import Conexion
from DTO.Reservas import Reserva
from Utils.Validaciones import (
    validar_cantidad_personas,
    validar_cupos_disponibles,
    validar_cupos_no_negativos,
    validar_estado_reserva,
    validar_paquete_encontrado,
)

host = "localhost"
user = "userempresa"
password = "Viajeav123@"
db = "viajesaventura"

def _id_reserva(reserva):
    if isinstance(reserva, int):
        return reserva
    if isinstance(reserva, dict):
        return reserva.get("id_reserva", reserva.get("reserva_id"))
    return getattr(reserva, "reserva_id", getattr(reserva, "id_reserva", reserva))


def _crear_reserva(fila):
    return Reserva(
        reserva_id=fila["id_reserva"],
        id_usuario=fila["id_usuario"],
        id_paquete=fila["id_paquete"],
        fecha_reserva=fila["fecha_reserva"],
        cantidad_personas=fila["cantidad_personas"],
        costo_final=fila["costo_final"],
        estado=fila["estado"],
        nombre_usuario=fila.get("nombre_usuario"),
    )


def agregar(t):
    cantidad = validar_cantidad_personas(t.cantidad_personas)
    estado = validar_estado_reserva(t.estado)
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            """
            SELECT costo_total, cupos_disponibles
            FROM paquetes_turisticos
            WHERE id_paquete=%s
            FOR UPDATE
            """,
            (t.id_paquete,),
        )
        paquete = cursor.fetchone()
        validar_paquete_encontrado(paquete)
        if estado == "CONFIRMADA":
            validar_cupos_disponibles(paquete["cupos_disponibles"], cantidad)
            con.ejecuta_query(
                """
                UPDATE paquetes_turisticos
                SET cupos_disponibles=cupos_disponibles-%s
                WHERE id_paquete=%s
                """,
                (cantidad, t.id_paquete),
            )

        costo_final = float(paquete["costo_total"]) * cantidad
        if t.fecha_reserva is None:
            con.ejecuta_query(
                """
                INSERT INTO reservas
                    (id_usuario, id_paquete, cantidad_personas, costo_final, estado)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (t.id_usuario, t.id_paquete, cantidad, costo_final, estado),
            )
        else:
            con.ejecuta_query(
                """
                INSERT INTO reservas
                    (id_usuario, id_paquete, fecha_reserva, cantidad_personas,
                     costo_final, estado)
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (
                    t.id_usuario,
                    t.id_paquete,
                    t.fecha_reserva,
                    cantidad,
                    costo_final,
                    estado,
                ),
            )
        con.commit()
        return True
    except Exception:
        con.rollback()
        raise
    finally:
        con.desconectar()


def modificar(t):
    id_reserva = _id_reserva(t)
    cantidad_nueva = validar_cantidad_personas(t.cantidad_personas)
    estado_nuevo = validar_estado_reserva(t.estado)
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT * FROM reservas WHERE id_reserva=%s FOR UPDATE",
            (id_reserva,),
        )
        anterior = cursor.fetchone()
        if anterior is None:
            return False
        if anterior["estado"] != "CONFIRMADA":
            return False

        movimientos = {}
        movimientos[anterior["id_paquete"]] = (
            movimientos.get(anterior["id_paquete"], 0)
            + anterior["cantidad_personas"]
        )
        if estado_nuevo == "CONFIRMADA":
            movimientos[t.id_paquete] = (
                movimientos.get(t.id_paquete, 0) - cantidad_nueva
            )

        id_paquetes_necesarios = set(movimientos)
        id_paquetes_necesarios.add(t.id_paquete)
        paquetes = {}
        for id_paquete in sorted(id_paquetes_necesarios):
            cursor = con.ejecuta_query(
                """
                SELECT costo_total, cupos_disponibles
                FROM paquetes_turisticos
                WHERE id_paquete=%s
                FOR UPDATE
                """,
                (id_paquete,),
            )
            paquete = cursor.fetchone()
            validar_paquete_encontrado(paquete)
            paquetes[id_paquete] = paquete

        for id_paquete, movimiento in movimientos.items():
            nuevos_cupos = paquetes[id_paquete]["cupos_disponibles"] + movimiento
            validar_cupos_no_negativos(nuevos_cupos)
            con.ejecuta_query(
                "UPDATE paquetes_turisticos SET cupos_disponibles=%s WHERE id_paquete=%s",
                (nuevos_cupos, id_paquete),
            )

        costo_final = float(paquetes[t.id_paquete]["costo_total"]) * cantidad_nueva
        if t.fecha_reserva is None:
            con.ejecuta_query(
                """
                UPDATE reservas
                SET id_usuario=%s, id_paquete=%s, cantidad_personas=%s,
                    costo_final=%s, estado=%s
                WHERE id_reserva=%s
                """,
                (
                    t.id_usuario,
                    t.id_paquete,
                    cantidad_nueva,
                    costo_final,
                    estado_nuevo,
                    id_reserva,
                ),
            )
        else:
            con.ejecuta_query(
                """
                UPDATE reservas
                SET id_usuario=%s, id_paquete=%s, fecha_reserva=%s,
                    cantidad_personas=%s, costo_final=%s, estado=%s
                WHERE id_reserva=%s
                """,
                (
                    t.id_usuario,
                    t.id_paquete,
                    t.fecha_reserva,
                    cantidad_nueva,
                    costo_final,
                    estado_nuevo,
                    id_reserva,
                ),
            )
        con.commit()
        return True
    except Exception:
        con.rollback()
        raise
    finally:
        con.desconectar()


def eliminar(t):
    id_reserva = _id_reserva(t)
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT id_paquete, cantidad_personas, estado "
            "FROM reservas WHERE id_reserva=%s FOR UPDATE",
            (id_reserva,),
        )
        reserva = cursor.fetchone()
        if reserva is None:
            return False
        if reserva["estado"] == "CONFIRMADA":
            con.ejecuta_query(
                """
                UPDATE paquetes_turisticos
                SET cupos_disponibles=cupos_disponibles+%s
                WHERE id_paquete=%s
                """,
                (reserva["cantidad_personas"], reserva["id_paquete"]),
            )
        cursor = con.ejecuta_query(
            "DELETE FROM reservas WHERE id_reserva=%s",
            (id_reserva,),
        )
        con.commit()
        return cursor.rowcount > 0
    except Exception:
        con.rollback()
        raise
    finally:
        con.desconectar()


def consultar(t):
    id_reserva = _id_reserva(t)
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT * FROM reservas WHERE id_reserva=%s",
            (id_reserva,),
        )
        fila = cursor.fetchone()
        return _crear_reserva(fila) if fila else None
    finally:
        con.desconectar()


def consultar_por_usuario(id_usuario):
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            """
            SELECT reservas.*,
                   CONCAT_WS(' ', usuarios.nombre, usuarios.apellido) AS nombre_usuario
            FROM reservas
            LEFT JOIN usuarios ON usuarios.id_usuario = reservas.id_usuario
            WHERE reservas.id_usuario=%s
            ORDER BY reservas.fecha_reserva DESC, reservas.id_reserva DESC
            """,
            (id_usuario,),
        )
        return [_crear_reserva(fila) for fila in cursor.fetchall()]
    finally:
        con.desconectar()


def consultar_todos():
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            """
            SELECT reservas.*,
                   CONCAT_WS(' ', usuarios.nombre, usuarios.apellido) AS nombre_usuario
            FROM reservas
            LEFT JOIN usuarios ON usuarios.id_usuario = reservas.id_usuario
            ORDER BY reservas.fecha_reserva DESC, reservas.id_reserva DESC
            """
        )
        return [_crear_reserva(fila) for fila in cursor.fetchall()]
    finally:
        con.desconectar()