from getpass import getpass
import os
import bcrypt
import bcrypt
import DAO.CRUDUsuario as CRUDUsuario
from DTO.Admin import Administrador
from DTO.Cliente import Cliente
import Utils.Validaciones as Validaciones


def agregarUsuario(permitir_administrador=False):
    os.system("cls")
    print("----Agregar Usuario----")
    while True:
        nombre = input("Ingrese el nombre del usuario: ").strip()
        try:
            Validaciones.validar_nombre(nombre)
            break
        except ValueError as error:
            print("{0}. Intente nuevamente.".format(error))
    while True:
        apellido = input("Ingrese el apellido del usuario: ").strip()
        try:
            Validaciones.validar_nombre(apellido)
            break
        except ValueError as error:
            print("{0}. Intente nuevamente.".format(error))
    while True:
        username = input("Ingrese el nombre de la cuenta del usuario con la que iniciará sesión: ").strip()
        if username and not CRUDUsuario.existe_username(username):
            break
        print("El nombre de usuario está vacío o ya existe. Intente nuevamente.")
    while True:
        correo = input("Ingrese el correo del usuario: ")
        valido = CRUDUsuario.validar_correo(correo)
        if valido:
            break
        else:
            print("El correo debe contener '@' y un dominio válido. Intente nuevamente.")
    while True:
        telefono = input("Ingrese el teléfono del usuario: ")
        if CRUDUsuario.validar_telefono(telefono):
            break
        else:
            print("El teléfono debe tener exactamente 8 dígitos. Intente nuevamente.")
    while True:
        getpass1 = getpass("Ingrese la contraseña del usuario: ")
        getpass2 = getpass("Confirme la contraseña del usuario: ")
        if getpass1 != getpass2:
            print("Las contraseñas no coinciden. Intente nuevamente.")
            continue
        if getpass1 == "":
            print("La contraseña no puede estar vacía. Intente nuevamente.")
            continue
        valido = CRUDUsuario.validar_contrasena(getpass1)
        if valido:
            break
        print("La contreseña debe tener al menos 8 caracteres, una letra mayúscula, una letra minúscula y un número. Intente nuevamente.")
    if permitir_administrador:
        while True:
            rol = input(
                "Ingrese el rol del usuario (1 para administrador, 2 para cliente): "
            ).strip()
            if rol == "1":
                rol = "administrador"
                break
            elif rol == "2":
                rol = "cliente"
                break
            print("El rol debe ser 1 para administrador o 2 para cliente.")
    else:
        rol = "cliente"

    clase_usuario = Administrador if rol == "administrador" else Cliente
    usuario = clase_usuario(
        nombre=nombre,
        apellido=apellido,
        correo=correo,
        username=username,
        telefono=telefono,
        clave_hash=getpass1,
        rol=rol,
    )
    resultado = CRUDUsuario.agregar(usuario)

    if resultado:
        print("Usuario agregado exitosamente.")
    else:
        print("Error al agregar el usuario.")


def buscarUsuario():
    os.system("cls")
    print("----Buscar Usuario----")
    correo = input("Ingrese el correo del usuario: ").strip()
    usuario = CRUDUsuario.consultar_por_correo(correo)

    if usuario:
        print(
            f"ID: {usuario.id_usuario}, Usuario: {usuario.username}, Nombre: {usuario.nombre}, "
            f"Correo: {usuario.correo}, Teléfono: {usuario.telefono}, "
            f"Rol: {usuario.rol}"
        )
    else:
        print("Usuario no encontrado.")
    input("Presione Enter para continuar...")


def mostrarUsuarios():
    os.system("cls")
    print("----Lista de Usuarios----")
    usuarios = CRUDUsuario.consultar_todos()
    if not usuarios:
        print("No se encontraron usuarios.")
        input("Presione Enter para continuar...")
        return

    administradores = [
        usuario
        for usuario in usuarios
        if str(usuario.rol or "").strip().upper() in ("ADMIN", "ADMINISTRADOR")
    ]
    clientes = [
        usuario
        for usuario in usuarios
        if str(usuario.rol or "").strip().upper() == "CLIENTE"
    ]

    for titulo, usuarios_rol in (
        ("Administradores", administradores),
        ("Clientes", clientes),
    ):
        print("\n----{0}----".format(titulo))
        if not usuarios_rol:
            print("No hay {0}.".format(titulo.lower()))
            continue
        for usuario in usuarios_rol:
            print(
                f"ID: {usuario.id_usuario}, Usuario: {usuario.username}, "
                f"Nombre: {usuario.nombre}, Correo: {usuario.correo}, "
                f"Teléfono: {usuario.telefono}, Rol: {usuario.rol}"
            )
    input("Presione Enter para continuar...")


def modificarUsuario():
    os.system("cls")
    print("----Modificar Usuario----")
    mostrarUsuarios()
    id_usuario = input("Ingrese el ID del usuario a modificar: ")
    usuario_existente = CRUDUsuario.consultar(id_usuario)

    if not usuario_existente:
        print("Usuario no encontrado.")
        return

    while True:
        nombre = input("Ingrese el nuevo nombre del usuario: ").strip()
        try:
            Validaciones.validar_nombre(nombre)
            break
        except ValueError as error:
            print("{0}. Intente nuevamente.".format(error))
    while True:
        apellido = input("Ingrese el nuevo apellido del usuario: ").strip()
        try:
            Validaciones.validar_nombre(apellido)
            break
        except ValueError as error:
            print("{0}. Intente nuevamente.".format(error))
    while True:
        username = input("Ingrese el nuevo nombre de la cuenta del Usuario: ").strip()
        if username:
            break
        print("El nombre de usuario no puede estar vacío.")
    while True:
        correo = input("Ingrese el nuevo correo del usuario: ")
        valido = CRUDUsuario.validar_correo(correo)
        if valido:
            break
        else:
            print("El correo debe contener '@' y un dominio válido. Intente nuevamente.")
    while True:
        telefono = input("Ingrese el nuevo teléfono del usuario: ")
        if CRUDUsuario.validar_telefono(telefono):
            break
        else:
            print("El teléfono debe tener exactamente 8 dígitos. Intente nuevamente.")
    while True:
        clave_hash = getpass("Ingrese la nueva contraseña del usuario: ")
        if CRUDUsuario.validar_contrasena(clave_hash):
            break
        print("La contraseña debe tener 8 caracteres, mayúscula, minúscula y número.")
    while True:
        rol = input(
            "Ingrese el nuevo rol del usuario (1 para administrador, 2 para cliente): "
        ).strip()
        if rol == "1":
            rol = "administrador"
            break
        elif rol == "2":
            rol = "cliente"
            break
        else:
            print("El rol debe ser 1 para administrador o 2 para cliente. Intente nuevamente.")

    clase_usuario = Administrador if rol == "administrador" else Cliente
    usuario_modificado = clase_usuario(
        nombre=nombre,
        apellido=apellido,
        correo=correo,
        username=username,
        telefono=telefono,
        clave_hash=clave_hash,
        rol=rol,
        id_usuario=id_usuario,
    )
    resultado = CRUDUsuario.modificar(usuario_modificado)

    if resultado:
        print("Usuario modificado exitosamente.")
    else:
        print("Error al modificar el usuario.")


def eliminarUsuario(id_usuario_actual=None):
    os.system("cls")
    print("----Eliminar Usuario----")
    mostrarUsuarios()
    id_usuario = input("Ingrese el ID del usuario a eliminar: ")
    if str(id_usuario) == str(id_usuario_actual):
        print("No puede eliminar la cuenta con la que inició sesión.")
        return
    usuario_existente = CRUDUsuario.consultar(id_usuario)

    if not usuario_existente:
        print("Usuario no encontrado.")
        return

    confirmacion = input(f"¿Está seguro de que desea eliminar al usuario con ID {id_usuario}? (s/n): ")
    if confirmacion.lower() == 's':
        resultado = CRUDUsuario.eliminar(id_usuario)
        if resultado:
            print("Usuario eliminado exitosamente.")
        else:
            print("Error al eliminar el usuario.")
    else:
        print("Operación cancelada.")


def login(username, password):
    if not isinstance(username, str) or not username.strip():
        return None
    if not isinstance(password, str):
        return None

    usuario = CRUDUsuario.consultar_por_username(username.strip())
    if usuario is None:
        return None

    if not bcrypt.checkpw(
        password.encode("utf-8"),
        usuario.clave_hash.encode("utf-8"),
    ):
        return None

    return usuario


