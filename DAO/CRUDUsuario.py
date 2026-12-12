import bcrypt

from DAO.Conexion import Conexion
from DTO.Admin import Administrador
from DTO.Cliente import Cliente
from Utils.Validaciones import validar_contrasena, validar_correo, validar_telefono

host = "localhost"
user = "userempresa"
password = "Viajeav123@"
db = "viajesaventura"


def _crear_usuario(fila):
    clase_usuario = Administrador if fila["rol"] == "ADMIN" else Cliente
    return clase_usuario(
        id_usuario=fila["id_usuario"],
        nombre=fila["nombre"],
        apellido=fila["apellido"],
        correo=fila["correo"],
        username=fila["username"],
        telefono=fila["telefono"],
        clave_hash=fila["clave_hash"],
        rol=fila["rol"],
        fecha_registro=fila["fecha_registro"],
    )


def _id_usuario(usuario):
    if isinstance(usuario, dict):
        return usuario.get("id_usuario")
    return getattr(usuario, "id_usuario", usuario)


def existe_username(username):
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT 1 FROM usuarios WHERE username=%s",
            (username,),
        )
        return cursor.fetchone() is not None
    finally:
        con.desconectar()

def existe_administrador():
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT 1 FROM usuarios WHERE rol=%s LIMIT 1",
            ("ADMIN",),
        )
        return cursor.fetchone() is not None
    finally:
        con.desconectar()


def consultar_por_username(username):
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT * FROM usuarios WHERE username=%s",
            (username,),
        )
        fila = cursor.fetchone()
        return _crear_usuario(fila) if fila else None
    finally:
        con.desconectar()


def consultar_por_correo(correo):
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT * FROM usuarios WHERE correo=%s",
            (correo,),
        )
        fila = cursor.fetchone()
        return _crear_usuario(fila) if fila else None
    finally:
        con.desconectar()


def agregar(t):
    if not t.username or not t.username.strip():
        raise ValueError("El nombre de usuario es obligatorio")
    if not validar_correo(t.correo):
        raise ValueError("Correo electrónico no válido")
    if not validar_contrasena(t.clave_hash):
        raise ValueError("La contraseña no cumple los requisitos")
    if t.telefono and not validar_telefono(t.telefono):
        raise ValueError("El teléfono debe tener exactamente 8 dígitos")

    roles = {
        "administrador": "ADMIN",
        "admin": "ADMIN",
        "cliente": "CLIENTE",
    }
    rol = roles.get(t.rol.lower())
    if not rol:
        raise ValueError("Rol de usuario no válido")

    hashed_password = bcrypt.hashpw(
        t.clave_hash.encode("utf-8"),
        bcrypt.gensalt(),
    ).decode("utf-8")
    con = Conexion(host, user, password, db)
    try:
        con.ejecuta_query(
            """
            INSERT INTO usuarios
                (nombre, apellido, correo, username, telefono, clave_hash, rol)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """,
            (
                t.nombre,
                t.apellido,
                t.correo,
                t.username.strip(),
                t.telefono,
                hashed_password,
                rol,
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
    if not t.username or not t.username.strip():
        raise ValueError("El nombre de usuario es obligatorio")
    if not validar_correo(t.correo):
        raise ValueError("Correo electrónico no válido")
    if not validar_contrasena(t.clave_hash):
        raise ValueError("La contraseña no cumple los requisitos")
    if t.telefono and not validar_telefono(t.telefono):
        raise ValueError("El teléfono debe tener exactamente 8 dígitos")

    roles = {
        "administrador": "ADMIN",
        "admin": "ADMIN",
        "cliente": "CLIENTE",
    }
    rol = roles.get(t.rol.lower())
    if not rol:
        raise ValueError("Rol de usuario no válido")
    hashed_password = bcrypt.hashpw(
        t.clave_hash.encode("utf-8"),
        bcrypt.gensalt(),
    ).decode("utf-8")

    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            """
            UPDATE usuarios
            SET nombre=%s, apellido=%s, correo=%s, username=%s,
                telefono=%s, clave_hash=%s, rol=%s
            WHERE id_usuario=%s
            """,
            (
                t.nombre,
                t.apellido,
                t.correo,
                t.username.strip(),
                t.telefono,
                hashed_password,
                rol,
                t.id_usuario,
            ),
        )
        con.commit()
        return cursor.rowcount > 0
    except Exception:
        con.rollback()
        raise
    finally:
        con.desconectar()

def eliminar(t):
    id_usuario = _id_usuario(t)
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "DELETE FROM usuarios WHERE id_usuario=%s",
            (id_usuario,),
        )
        con.commit()
        return cursor.rowcount > 0
    except Exception:
        con.rollback()
        raise
    finally:
        con.desconectar()


def consultar(t):
    id_usuario = _id_usuario(t)
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT * FROM usuarios WHERE id_usuario=%s",
            (id_usuario,),
        )
        fila = cursor.fetchone()
        return _crear_usuario(fila) if fila else None
    finally:
        con.desconectar()


def consultar_todos():
    con = Conexion(host, user, password, db)
    try:
        cursor = con.ejecuta_query(
            "SELECT * FROM usuarios ORDER BY id_usuario"
        )
        return [_crear_usuario(fila) for fila in cursor.fetchall()]
    finally:
        con.desconectar()
