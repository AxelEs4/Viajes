import DAO.CRUDDestinos as CRUDDestinos
from DTO.Destinos import Destino
import Utils.Validaciones as Validaciones
import os


def _leer_id(prompt, permitir_cero=False):
    while True:
        try:
            id_destino = int(input(prompt))
            if id_destino > 0 or (permitir_cero and id_destino == 0):
                return id_destino
        except ValueError:
            pass
        if permitir_cero:
            print("Ingrese cero para cancelar o un ID numérico mayor que cero.")
        else:
            print("Ingrese un ID numérico mayor que cero.")


def _leer_costo(prompt, actual=None):
    while True:
        valor = input(prompt).strip()
        if not valor and actual is not None:
            return actual
        try:
            costo = float(valor)
        except ValueError:
            print("Ingrese un costo numérico.")
            continue
        if Validaciones.validar_costo(costo):
            return costo
        print("El costo debe ser mayor que cero.")


def _mostrar(destinos):
    if not destinos:
        os.system("cls")
        print("No se encontraron destinos.")
        input("Presione Enter para continuar...")
        return
    for destino in destinos:
        estado = "Disponible" if destino.disponibilidad else "No disponible"
        print(
            "ID: {0} | Nombre: {1} | Costo: ${2:.2f} | Estado: {3}".format(
                destino.destino_id,
                destino.nombre,
                destino.costo_base,
                estado,
            )
        )
        print("Descripción: {0}".format(destino.descripcion or "Sin descripción"))
        print("Actividades: {0}".format(destino.actividades or "Sin actividades"))


def mostrarDestinos(disponibles=False):
    try:
        os.system("cls")
        print("----Lista de destinos disponibles----" if disponibles else "----Lista de destinos----")
        destinos = (
            CRUDDestinos.consultar_disponibles()
            if disponibles
            else CRUDDestinos.consultar_todos()
        )
        _mostrar(destinos)
    except Exception as error:
        print("No se pudieron consultar los destinos: {0}".format(error))
    input("Presione Enter para continuar...")



def buscarDestino():
    try:
        os.system("cls")
        print("----Buscar destino----")
        destinos = CRUDDestinos.consultar_todos()
        if not destinos:
            print("No hay destinos registrados en la lista.")
        else:
            for destino in destinos:
                print(
                    "ID: {0} | Nombre: {1}".format(
                        destino.destino_id,
                        destino.nombre,
                    )
                )
        id_destino = _leer_id(
            "Ingrese el ID del destino (0 para cancelar): ",
            permitir_cero=True,
        )
        if id_destino == 0:
            print("Operación cancelada.")
        else:
            destino = CRUDDestinos.consultar(id_destino)
            if destino:
                _mostrar([destino])
            else:
                print("Destino no encontrado.")
    except Exception as error:
        print("No se pudo consultar el destino: {0}".format(error))
    input("Presione Enter para volver al menú...")


def agregarDestino():
    os.system("cls")
    print("----Agregar destino----")
    while True:
        nombre = input("Ingrese el nombre del destino: ").strip()
        try:
            Validaciones.validar_nombre(nombre)
            break
        except ValueError as error:
            print("{0}. Intente nuevamente.".format(error))
    descripcion = input("Ingrese una descripción: ").strip()
    actividades = input("Ingrese las actividades: ").strip()
    costo_base = _leer_costo("Ingrese el costo base: ")
    disponible = input("¿Está disponible? (s/n): ").strip().lower()
    while disponible not in ("s", "n"):
        print("Ingrese 's' para sí o 'n' para no.")
        disponible = input("¿Está disponible? (s/n): ").strip().lower()

    try:
        resultado = CRUDDestinos.agregar(
            Destino(
                nombre=nombre,
                descripcion=descripcion,
                actividades=actividades,
                costo_base=costo_base,
                disponibilidad=disponible == "s",
            )
        )
        print("Destino agregado exitosamente." if resultado else "No se pudo agregar el destino.")
    except Exception as error:
        print("Error al agregar el destino: {0}".format(error))


def modificarDestino():
    try:
        os.system("cls")
        print("----Modificar destino----")
        mostrarDestinos()
        print("Seleccione el destino que desea modificar o ingrese '0' para cancelar la operación.")
        id_destino = _leer_id(
            "Ingrese el ID del destino a modificar: ",
            permitir_cero=True,
        )
        if id_destino != 0 and CRUDDestinos.consultar(id_destino) is None:
            print("Destino no encontrado.")
            input("Presione Enter para continuar...")
            return
        elif id_destino == 0:
            print("Operación cancelada.")
            input("Presione Enter para continuar...")
            return
        existente = CRUDDestinos.consultar(id_destino)
        if not existente:
            print("Destino no encontrado.")
            return

        nombre = input("Nuevo nombre [{0}]: ".format(existente.nombre)).strip()
        descripcion = input(
            "Nueva descripción [{0}]: ".format(existente.descripcion or "")
        ).strip()
        actividades = input(
            "Nuevas actividades [{0}]: ".format(existente.actividades or "")
        ).strip()
        costo_base = _leer_costo(
            "Nuevo costo base [{0}]: ".format(existente.costo_base),
            existente.costo_base,
        )
        disponible = input(
            "Disponibilidad (s/n) [{0}]: ".format(
                "s" if existente.disponibilidad else "n"
            )
        ).strip().lower()
        while disponible and disponible not in ("s", "n"):
            print("Ingrese 's', 'n' o deje vacío para conservar.")
            disponible = input("Disponibilidad (s/n): ").strip().lower()

        destino = Destino(
            nombre=nombre or existente.nombre,
            descripcion=descripcion or existente.descripcion,
            actividades=actividades or existente.actividades,
            costo_base=costo_base,
            disponibilidad=(
                existente.disponibilidad if not disponible else disponible == "s"
            ),
            destino_id=id_destino,
        )
        if CRUDDestinos.modificar(destino):
            print("Destino modificado exitosamente.")
        else:
            print("No se pudo modificar el destino.")
    except Exception as error:
        print("Error al modificar el destino: {0}".format(error))


def eliminarDestino():
    os.system("cls")
    print("----Eliminar destino----")
    try:
        destinos = CRUDDestinos.consultar_todos()
        if not destinos:
            print("No hay destinos disponibles para eliminar.")
            input("Presione Enter para continuar...")
            return
        _mostrar(destinos)
        id_destino = _leer_id(
            "Ingrese el ID del destino a eliminar (0 para cancelar): ",
            permitir_cero=True,
        )
        if id_destino != 0:
            if CRUDDestinos.consultar(id_destino) is None:
                print("Opción no valido o no existe.")
                input("Presione Enter para continuar...")
        if id_destino == 0:
            print("Operación cancelada.")
            input("Presione Enter para continuar...")
            return
        if CRUDDestinos.consultar(id_destino) is None:
            print("Destino no encontrado.")
            input("Presione Enter para continuar...")
            return
        confirmacion = input(
            "¿Está seguro de eliminar el destino {0}? (s/n): ".format(id_destino)
        ).strip().lower()
        if confirmacion != "s":
            print("Operación cancelada.")
            input("Presione Enter para continuar...")
            return
        if CRUDDestinos.eliminar(id_destino):
            print("Destino eliminado exitosamente.")
        else:
            print("No se pudo eliminar el destino.")
    except Exception as error:
        print("Error al eliminar el destino: {0}".format(error))
        input("Presione Enter para continuar...")


def menuDestinos():
    while True:
        os.system("cls")
        print("\n----Menú de destinos----")
        print("1. Agregar destino")
        print("2. Mostrar destinos")
        print("3. Buscar destino")
        print("4. Modificar destino")
        print("5. Eliminar destino")
        print("0. Volver")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            agregarDestino()
        elif opcion == "2":
            mostrarDestinos()
        elif opcion == "3":
            buscarDestino()
        elif opcion == "4":
            modificarDestino()
        elif opcion == "5":
            eliminarDestino()
        elif opcion == "0":
            return
        else:
            print("Tecla inválida. Intente nuevamente.")
            input("Presione Enter para continuar...")