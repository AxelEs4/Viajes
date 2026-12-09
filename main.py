import os
from getpass import getpass

import DAO.CRUDUsuario as CRUDUsuario
import UI.UsuarioMenu as UsuarioMenu   

def main():
    # Verificar si el administrador semilla existe
    if not CRUDUsuario.existe_username("admin"):
        print("No se encontró un administrador semilla. Creando uno...")
        os.system("python seed_admin.py")
        ingresar_usuario()
    else:
        print("Administrador semilla ya existe.")
        ingresar_usuario()

def ingresar_usuario():
    os.system("cls")
    try:
        print("----Viajes Aventura----")
        print("1. iniciar sesión")
        print("2. registrarse")
        print("3. salir")

        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            username = input("Ingrese su nombre de usuario: ")
            password = getpass("Ingrese su contraseña: ")
            usuario = UsuarioMenu.login(username, password)
            if usuario:
                UsuarioMenu.menuUsuario(usuario)
            else:
                print("Usuario o contraseña incorrectos.")
        elif opcion == "2":
            UsuarioMenu.agregarUsuario()
    except Exception as e:
        print(f"Error al mostrar el menú: {e}")

if __name__ == "__main__":
    main()