from getpass import getpass

import bcrypt
import bcrypt
import DAO.CRUDUsuario as CRUDUsuario
from DTO.Admin import Administrador
from DTO.Cliente import Cliente


def agregarUsuario():
    print("----Agregar Usuario----")
    while True:
        nombre = input("Ingrese el nombre del usuario: ")
        if nombre.isalpha():
            break
        else:
            print("El nombre debe contener solo letras. Intente nuevamente.")
    while True:
        apellido = input("Ingrese el apellido del usuario: ")
        if apellido.isalpha():
            break
        else:
            print("El apellido debe contener solo letras. Intente nuevamente.")
    while True:
        username = input("Ingrese el nombre de usuario: ").strip()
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
        if telefono.isdigit():
            break
        else:
            print("El teléfono debe contener solo números. Intente nuevamente.")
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
    while True:
        rol = int(input("Ingrese el rol del usuario (1 para administrador, 2 para cliente): "))
        if rol == 1:
            rol = "administrador"
            break
        elif rol == 2:
            rol = "cliente"
            break
        else:
            print("El rol debe ser 1 para administrador o 2 para cliente. Intente nuevamente.")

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


def mostrarUsuarios():
    print("----Lista de Usuarios----")
    usuarios = CRUDUsuario.consultar(Usuario())
    if usuarios:
        for usuario in usuarios:
            print(f"ID: {usuario.id_usuario}, Usuario: {usuario.username}, Nombre: {usuario.nombre}, Correo: {usuario.correo}, Teléfono: {usuario.telefono}, Rol: {usuario.rol}")
    else:
        print("No se encontraron usuarios.")


def modificarUsuario():
    print("----Modificar Usuario----")
    mostrarUsuarios()
    id_usuario = input("Ingrese el ID del usuario a modificar: ")
    usuario_existente = CRUDUsuario.consultar(id_usuario)

    if not usuario_existente:
        print("Usuario no encontrado.")
        return

    while True:
        nombre = input("Ingrese el nuevo nombre del usuario: ")
        if nombre.isalpha():
            break
        else:
            print("El nombre debe contener solo letras. Intente nuevamente.")
    while True:
        apellido = input("Ingrese el nuevo apellido del usuario: ")
        if apellido.isalpha():
            break
        else:
            print("El apellido debe contener solo letras. Intente nuevamente.")
    while True:
        username = input("Ingrese el nuevo nombre de usuario: ").strip()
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
        if telefono.isdigit():
            break
        else:
            print("El teléfono debe contener solo números. Intente nuevamente.")
    while True:
        clave_hash = getpass("Ingrese la nueva contraseña del usuario: ")
        if CRUDUsuario.validar_contrasena(clave_hash):
            break
        print("La contraseña debe tener 8 caracteres, mayúscula, minúscula y número.")
    while True:
        rol = int(input("Ingrese el nuevo rol del usuario (1 para administrador, 2 para cliente): "))
        if rol == 1:
            rol = "administrador"
            break
        elif rol == 2:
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


def eliminarUsuario():
    print("----Eliminar Usuario----")
    mostrarUsuarios()
    id_usuario = input("Ingrese el ID del usuario a eliminar: ")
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


def menuUsuario(usuario):
    import UI.DestinoMenu as DestinoMenu
    import UI.PaqueteTuristicoMenu as PaqueteTuristicoMenu
    import UI.ReservasMenu as ReservasMenu

    rol = str(usuario.rol or "").strip().upper()
    es_admin = rol in ("ADMIN", "ADMINISTRADOR")
    while True:
        print("\n----Menú principal----")
        if es_admin:
            print("1. Administrar destinos")
            print("2. Administrar paquetes turísticos")
            print("3. Administrar reservas")
        else:
            print("1. Consultar destinos disponibles")
            print("2. Consultar paquetes disponibles")
            print("3. Mis reservas")
        print("0. Cerrar sesión")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            if es_admin:
                DestinoMenu.menuDestinos()
            else:
                DestinoMenu.mostrarDestinos(disponibles=True)
        elif opcion == "2":
            if es_admin:
                PaqueteTuristicoMenu.menuPaquetes()
            else:
                PaqueteTuristicoMenu.mostrarPaquetes(disponibles=True)
        elif opcion == "3":
            ReservasMenu.menuReservas(usuario.id_usuario, usuario.rol)
        elif opcion == "0":
            return
        else:
            print("Opción no válida.")
