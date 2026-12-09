from DAO.Conexion import Conexion
from DTO.PaquetesDestino import PaquetesDestino
from Utils.Validaciones import validar_destino_disponible, validar_ids_destinos

host = "localhost"
user = "userempresa"
password = "Viajeav123@"
db = "viajesaventura"


def _ids(paquete, destino=None):
    if destino is None and hasattr(paquete, "paquete_id"):
        return paquete.paquete_id, paquete.destino_id
    if isinstance(paquete, dict) and destino is None:
        return (
            paquete.get("paquete_id", paquete.get("id_paquete")),
            paquete.get("destino_id", paquete.get("id_destino")),
        )
    return paquete, destino


def _actualizar_costo(con, id_paquete):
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


def agregar(paquete, destino=None):
    id_paquete, id_destino = _ids(paquete, destino)
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT id_destino FROM destinos WHERE id_destino=%s AND disponible=1",
            (id_destino,),
        )
        validar_destino_disponible(cursor.fetchone() is not None)

        con.ejecuta_query(
            "INSERT INTO paquete_destino (id_paquete, id_destino) VALUES (%s, %s)",
            (id_paquete, id_destino),
        )
        _actualizar_costo(con, id_paquete)
        con.commit()
        return True
    except Exception:
        con.rollback()
        raise
    finally:
        con.desconectar()


def eliminar(paquete, destino=None):
    id_paquete, id_destino = _ids(paquete, destino)
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT id_destino FROM paquete_destino "
            "WHERE id_paquete=%s FOR UPDATE",
            (id_paquete,),
        )
        ids_destinos = [fila["id_destino"] for fila in cursor.fetchall()]
        if id_destino not in ids_destinos:
            return False
        validar_ids_destinos(
            [id for id in ids_destinos if id != id_destino]
        )

        cursor = con.ejecuta_query(
            "DELETE FROM paquete_destino WHERE id_paquete=%s AND id_destino=%s",
            (id_paquete, id_destino),
        )
        if cursor.rowcount:
            _actualizar_costo(con, id_paquete)
        con.commit()
        return cursor.rowcount > 0
    except Exception:
        con.rollback()
        raise
    finally:
        con.desconectar()


def consultar_por_paquete(id_paquete):
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            """
            SELECT id_paquete, id_destino
            FROM paquete_destino
            WHERE id_paquete=%s
            ORDER BY id_destino
            """,
            (id_paquete,),
        )
        return [
            PaquetesDestino(fila["id_paquete"], fila["id_destino"])
            for fila in cursor.fetchall()
        ]
    finally:
        con.desconectar()


def consultar_por_destino(id_destino):
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            """
            SELECT id_paquete, id_destino
            FROM paquete_destino
            WHERE id_destino=%s
            ORDER BY id_paquete
            """,
            (id_destino,),
        )
        return [
            PaquetesDestino(fila["id_paquete"], fila["id_destino"])
            for fila in cursor.fetchall()
        ]
    finally:
        con.desconectar()


def consultar_todos():
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT id_paquete, id_destino FROM paquete_destino ORDER BY id_paquete, id_destino"
        )
        return [
            PaquetesDestino(fila["id_paquete"], fila["id_destino"])
            for fila in cursor.fetchall()
        ]
    finally:
        con.desconectar()