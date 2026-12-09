from DAO.Conexion import Conexion
from DTO.Destinos import Destino
from Utils.Validaciones import validar_destino

host = "localhost"
user = "userempresa"
password = "Viajeav123@"
db = "viajesaventura"


def _id_destino(destino):
    if isinstance(destino, int):
        return destino
    if isinstance(destino, dict):
        return destino.get("id_destino", destino.get("destino_id"))
    return getattr(destino, "destino_id", getattr(destino, "id_destino", destino))


def _crear_destino(fila):
    return Destino(
        nombre=fila["nombre"],
        descripcion=fila["descripcion"] or "",
        actividades=fila["actividades"] or "",
        costo_base=fila["costo_base"],
        disponibilidad=fila["disponible"],
        destino_id=fila["id_destino"],
    )


def _actualizar_costos_paquetes(con, ids_paquetes):
    for id_paquete in ids_paquetes:
        con.ejecuta_query(
            """
            UPDATE paquetes_turisticos
            SET costo_total = COALESCE((
                SELECT SUM(d.costo_base)
                FROM paquete_destino pd
                JOIN destinos d ON d.id_destino = pd.id_destino
                WHERE pd.id_paquete=%s
            ), 0)
            WHERE id_paquete=%s
            """,
            (id_paquete, id_paquete),
        )


def agregar(t):
    validar_destino(t)
    con = Conexion(host, user, password, db)
    try:
        con.ejecuta_query(
            """
            INSERT INTO destinos (nombre, descripcion, actividades, costo_base, disponible)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                t.nombre.strip(),
                t.descripcion,
                t.actividades,
                t.costo_base,
                bool(t.disponibilidad),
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
    validar_destino(t)
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT id_paquete FROM paquete_destino WHERE id_destino=%s",
            (_id_destino(t),),
        )
        paquetes = [fila["id_paquete"] for fila in cursor.fetchall()]
        cursor = con.ejecuta_query(
            """
            UPDATE destinos
            SET nombre=%s, descripcion=%s, actividades=%s,
                costo_base=%s, disponible=%s
            WHERE id_destino=%s
            """,
            (
                t.nombre.strip(),
                t.descripcion,
                t.actividades,
                t.costo_base,
                bool(t.disponibilidad),
                _id_destino(t),
            ),
        )
        if cursor.rowcount:
            _actualizar_costos_paquetes(con, paquetes)
        con.commit()
        return cursor.rowcount > 0
    except Exception:
        con.rollback()
        raise
    finally:
        con.desconectar()


def eliminar(t):
    id_destino = _id_destino(t)
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT id_paquete FROM paquete_destino WHERE id_destino=%s",
            (id_destino,),
        )
        paquetes = [fila["id_paquete"] for fila in cursor.fetchall()]
        cursor = con.ejecuta_query(
            "DELETE FROM destinos WHERE id_destino=%s",
            (id_destino,),
        )
        if cursor.rowcount:
            _actualizar_costos_paquetes(con, paquetes)
        con.commit()
        return cursor.rowcount > 0
    except Exception:
        con.rollback()
        raise
    finally:
        con.desconectar()


def consultar(t):
    id_destino = _id_destino(t)
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT * FROM destinos WHERE id_destino=%s",
            (id_destino,),
        )
        fila = cursor.fetchone()
        return _crear_destino(fila) if fila else None
    finally:
        con.desconectar()


def buscar_por_id(id_destino):
    return consultar(id_destino)


def consultar_todos():
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query("SELECT * FROM destinos ORDER BY id_destino")
        return [_crear_destino(fila) for fila in cursor.fetchall()]
    finally:
        con.desconectar()


def consultar_disponibles():
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT * FROM destinos WHERE disponible=1 ORDER BY id_destino"
        )
        return [_crear_destino(fila) for fila in cursor.fetchall()]
    finally:
        con.desconectar()