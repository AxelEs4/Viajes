from getpass import getpass

import DAO.CRUDUsuario as CRUDUsuario
from DTO.Usuario import Usuario
from Utils.Validaciones import validar_contrasena, validar_correo


ADMIN_EMAIL = "admin@viajesaventura.local"
ADMIN_USERNAME = "admin"
ADMIN_NAME = "Admin"
ADMIN_LASTNAME = "Semilla"


def crear_admin_semilla():
    if not validar_correo(ADMIN_EMAIL):
        raise ValueError("El correo del administrador semilla no es válido")

    if CRUDUsuario.existe_username(ADMIN_USERNAME):
        print(f"El administrador {ADMIN_USERNAME} ya existe; no se modificó.")
        return

    while True:
        password = getpass("Ingrese la contraseña del administrador: ")
        confirmacion = getpass("Confirme la contraseña: ")
        if password != confirmacion:
            print("Las contraseñas no coinciden. Intente nuevamente.")
            continue
        if not validar_contrasena(password):
            print(
                "La contraseña debe tener al menos 8 caracteres, "
                "una mayúscula, una minúscula y un número."
            )
            continue
        break

    administrador = Usuario(
        nombre=ADMIN_NAME,
        apellido=ADMIN_LASTNAME,
        correo=ADMIN_EMAIL,
        username=ADMIN_USERNAME,
        telefono=None,
        clave_hash=password,
        rol="ADMIN",
    )
    CRUDUsuario.agregar(administrador)
    print("Administrador semilla creado.")
    print(f"Usuario: {ADMIN_USERNAME}")
    print(f"Correo: {ADMIN_EMAIL}")


if __name__ == "__main__":
    crear_admin_semilla()
