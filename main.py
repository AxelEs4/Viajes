from getpass import getpass
import os

import DAO.CRUDUsuario as CRUDUsuario
import UI.DestinoMenu as DestinoMenu
import UI.PaqueteTuristicoMenu as PaqueteTuristicoMenu
import UI.ReservasMenu as ReservasMenu
import UI.UsuarioMenu as UsuarioMenu


def menu_admin(usuario):
    while True:
        os.system("cls")
        print("\n----Menú de administrador----")
        print("1. Administrar usuarios")
        print("2. Administrar destinos")
        print("3. Administrar paquetes turísticos")
        print("4. Administrar reservas")
        print("0. Cerrar sesión")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            menu_usuarios(usuario)
        elif opcion == "2":
            DestinoMenu.menuDestinos()
        elif opcion == "3":
            PaqueteTuristicoMenu.menuPaquetes()
        elif opcion == "4":
            ReservasMenu.menuReservas(usuario.id_usuario, "ADMIN")
        elif opcion == "0":
            return
        else:
            print("Tecla inválida. Intente nuevamente.")
            input("Presione Enter para continuar...")


def menu_usuarios(usuario):
    while True:
        os.system("cls")
        print("\n----Gestión de usuarios----")
        print("1. Registrar usuario")
        print("2. Mostrar usuarios")
        print("3. Buscar usuario por correo")
        print("4. Modificar usuario")
        print("5. Eliminar usuario")
        print("0. Volver")
        opcion = input("Seleccione una opción: ").strip()
        try:
            if opcion == "1":
                UsuarioMenu.agregarUsuario(permitir_administrador=True)
            elif opcion == "2":
                UsuarioMenu.mostrarUsuarios()
            elif opcion == "3":
                UsuarioMenu.buscarUsuario()
            elif opcion == "4":
                UsuarioMenu.modificarUsuario()
            elif opcion == "5":
                UsuarioMenu.eliminarUsuario(usuario.id_usuario)
            elif opcion == "0":
                return
            else:
                print("Tecla inválida. Intente nuevamente.")
                input("Presione Enter para continuar...")
        except Exception as error:
            print("No se pudo completar la operación: {0}".format(error))


def menu_cliente(usuario):
    while True:
        os.system("cls")
        print("\n----Menú de cliente----")
        print("1. Consultar destinos disponibles")
        print("2. Consultar paquetes disponibles")
        print("3. Reservas e historial")
        print("0. Cerrar sesión")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            DestinoMenu.mostrarDestinos(disponibles=True)
        elif opcion == "2":
            PaqueteTuristicoMenu.mostrarPaquetes(disponibles=True)
        elif opcion == "3":
            ReservasMenu.menuReservas(usuario.id_usuario, "CLIENTE")
        elif opcion == "0":
            return
        else:
            print("Tecla inválida. Intente nuevamente.")
            input("Presione Enter para continuar...")


def menu_por_rol(usuario):
    rol = str(usuario.rol or "").strip().upper()
    if rol in ("ADMIN", "ADMINISTRADOR"):
        menu_admin(usuario)
    elif rol == "CLIENTE":
        menu_cliente(usuario)
    else:
        print("El usuario tiene un rol no reconocido.")


def ingresar_usuario():
    while True:
        os.system("cls")
        print("\n----Viajes Aventura----")
        print("1. Iniciar sesión")
        print("2. Registrarse")
        print("3. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            os.system("cls")
            print("----Iniciar Sesión----")
            username = input("Ingrese su nombre de usuario: ").strip()
            clave = getpass("Ingrese su contraseña: ")
            try:
                usuario = UsuarioMenu.login(username, clave)
                if usuario is None:
                    print("Usuario o contraseña incorrectos.")
                    input("Presione Enter para continuar...")
                else:
                    menu_por_rol(usuario)
            except Exception as error:
                print("No se pudo iniciar sesión: {0}".format(error))
                input("Presione Enter para continuar...")
        elif opcion == "2":
            try:
                UsuarioMenu.agregarUsuario()
            except Exception as error:
                print("No se pudo registrar el usuario: {0}".format(error))
                input("Presione Enter para continuar...")
        elif opcion == "3":
            return
        else:
            print("Tecla inválida. Intente nuevamente.")
            input("Presione Enter para continuar...")


def main():
    if not CRUDUsuario.existe_username("admin"):
        print("No se encontró un administrador semilla. Creando uno...")
        os.system("python seed_admin.py")
        if not CRUDUsuario.existe_username("admin"):
            print("No se pudo crear el administrador semilla.")
            return
    else:
        print("Administrador semilla ya existe.")
    ingresar_usuario()


if __name__ == "__main__":
    main()
