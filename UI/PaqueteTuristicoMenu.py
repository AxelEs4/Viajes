import DAO.CRUDPaqueteTuristico as CRUDPaqueteTuristico
from DTO.PaqueteTuristico import PaqueteTuristico
from Utils.Validaciones import (
    validar_fecha_no_pasada,
    validar_ids_destinos,
    validar_nombre,
)
import UI.DestinoMenu as DestinoMenu
import os


def _leer_entero(prompt, minimo=1, actual=None):
    while True:
        valor = input(prompt).strip()
        if not valor and actual is not None:
            return actual
        try:
            numero = int(valor)
        except ValueError:
            print("Ingrese un número entero.")
            continue
        if numero >= minimo:
            return numero
        print("El valor debe ser mayor o igual a {0}.".format(minimo))


def _leer_destinos(prompt, actuales=None):
    while True:
        valor = input(prompt).strip()
        if not valor and actuales is not None:
            return actuales
        try:
            ids = [parte.strip() for parte in valor.split(",") if parte.strip()]
            return validar_ids_destinos(ids)
        except ValueError as error:
            print("Lista de destinos no válida: {0}".format(error))


def _leer_fecha(prompt, actual=None):
    while True:
        valor = input(prompt).strip()
        if not valor and actual is not None:
            valor = actual
        try:
            return validar_fecha_no_pasada(valor)
        except ValueError as error:
            print("Fecha no válida: {0}. Intente nuevamente.".format(error))


def _mostrar(paquetes):
    os.system("cls")
    if not paquetes:
        print("No se encontraron paquetes turísticos.")
        input("Presione Enter para continuar...")
        return
    for paquete in paquetes:
        print(
            "ID: {0} | Nombre: {1} | Fechas: {2} a {3} | Costo: ${4:.2f} | Cupos: {5}".format(
                paquete.id_paquete,
                paquete.nombre,
                paquete.fecha_inicio,
                paquete.fecha_fin,
                paquete.costo_total,
                paquete.cupos_disponibles,
            )
        )
        print(
            "IDs de destinos: {0}".format(
                ", ".join(str(id_destino) for id_destino in paquete.destinos)
                or "Sin destinos"
            )
        )


def mostrarPaquetes(disponibles=False):
    os.system("cls")
    print("----Lista de paquetes turísticos----")
    try:
        paquetes = (
            CRUDPaqueteTuristico.consultar_disponibles()
            if disponibles
            else CRUDPaqueteTuristico.consultar_todos()
        )
        _mostrar(paquetes)
        input("Presione Enter para continuar...")
    except Exception as error:
        print("No se pudieron consultar los paquetes: {0}".format(error))


def buscarPaquete():
    try:
        os.system("cls")
        print("----Buscar paquete turístico----")
        paquetes = CRUDPaqueteTuristico.consultar_todos()
        if not paquetes:
            print("No hay paquetes turísticos registrados.")
            input("Presione Enter para volver al menú...")
            return
        for paquete in paquetes:
            print(
                "ID: {0} | Nombre: {1}".format(
                    paquete.id_paquete,
                    paquete.nombre,
                )
            )
        id_paquete = _leer_entero(
            "Ingrese el ID del paquete (0 para cancelar): ",
            minimo=0,
        )
        if id_paquete == 0:
            print("Operación cancelada.")
        else:
            paquete = CRUDPaqueteTuristico.consultar(id_paquete)
            if paquete:
                _mostrar([paquete])
            else:
                print("Paquete no encontrado.")
    except Exception as error:
        print("No se pudo consultar el paquete: {0}".format(error))
    input("Presione Enter para volver al menú...")


def agregarPaquete():
    os.system("cls")
    print("----Agregar paquete turístico----")
    inicio = input("Presione Enter para comenzar o escriba 0 para cancelar: ").strip()
    if inicio == "0":
        print("Operación cancelada.")
        input("Presione Enter para volver al menú...")
        return
    while True:
        nombre = input("Ingrese el nombre del paquete: ").strip()
        try:
            validar_nombre(nombre)
            break
        except ValueError as error:
            print("{0}. Intente nuevamente.".format(error))
    fecha_inicio = _leer_fecha("Ingrese la fecha de inicio (AAAA-MM-DD): ")
    fecha_fin = _leer_fecha("Ingrese la fecha de término (AAAA-MM-DD): ")
    cupos = _leer_entero("Ingrese los cupos disponibles: ", minimo=0)
    DestinoMenu.mostrarDestinos()
    print("Ingrese los IDs de destinos separados por coma.")
    destinos = _leer_destinos("IDs de destinos: ")
    try:
        paquete = PaqueteTuristico(
            nombre=nombre,
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin,
            costo_total=0,
            cupos_disponibles=cupos,
            destinos=destinos,
        )
        if CRUDPaqueteTuristico.agregar(paquete):
            print("Paquete agregado exitosamente.")
        else:
            print("No se pudo agregar el paquete.")
    except Exception as error:
        print("Error al agregar el paquete: {0}".format(error))
    input("Presione Enter para continuar...")


def modificarPaquete():
    os.system("cls")
    print("----Modificar paquete turístico----")
    try:
        paquetes = CRUDPaqueteTuristico.consultar_todos()
        if not paquetes:
            print("No hay paquetes turísticos disponibles para modificar.")
            input("Presione Enter para volver al menú...")
            return
        _mostrar(paquetes)
        id_paquete = _leer_entero("Ingrese el ID del paquete a modificar: ")
        existente = CRUDPaqueteTuristico.consultar(id_paquete)
        if not existente:
            print("Paquete no encontrado.")
            return

        nombre = input("Nuevo nombre [{0}]: ".format(existente.nombre)).strip()
        fecha_inicio = _leer_fecha(
            "Nueva fecha de inicio [{0}]: ".format(existente.fecha_inicio),
            existente.fecha_inicio,
        )
        fecha_fin = _leer_fecha(
            "Nueva fecha de término [{0}]: ".format(existente.fecha_fin),
            existente.fecha_fin,
        )
        cupos = _leer_entero(
            "Nuevos cupos disponibles [{0}]: ".format(existente.cupos_disponibles),
            minimo=0,
            actual=existente.cupos_disponibles,
        )
        DestinoMenu.mostrarDestinos()
        print("Destinos actuales: {0}".format(", ".join(
            str(id_destino) for id_destino in existente.destinos
        )))
        destinos = _leer_destinos(
            "Nuevos IDs de destinos separados por coma [Enter para conservar]: ",
            actuales=existente.destinos,
        )

        paquete = PaqueteTuristico(
            id_paquete=id_paquete,
            nombre=nombre or existente.nombre,
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin,
            costo_total=existente.costo_total,
            cupos_disponibles=cupos,
            destinos=destinos,
        )
        if CRUDPaqueteTuristico.modificar(paquete):
            print("Paquete modificado exitosamente.")
        else:
            print("No se pudo modificar el paquete.")
    except Exception as error:
        print("Error al modificar el paquete: {0}".format(error))


def eliminarPaquete():
    os.system("cls")
    print("----Eliminar paquete turístico----")
    try:
        paquetes = CRUDPaqueteTuristico.consultar_todos()
        if not paquetes:
            print("No hay paquetes turísticos disponibles para eliminar.")
            input("Presione Enter para volver al menú...")
            return
        _mostrar(paquetes)
        id_paquete = _leer_entero(
            "Ingrese el ID del paquete a eliminar (0 para cancelar): ",
            minimo=0,
        )
        if id_paquete == 0:
            print("Operación cancelada.")
            return
        if CRUDPaqueteTuristico.consultar(id_paquete) is None:
            print("Paquete no encontrado.")
            return
        confirmacion = input(
            "¿Está seguro de eliminar el paquete {0}? (s/n): ".format(id_paquete)
        ).strip().lower()
        if confirmacion != "s":
            print("Operación cancelada.")
            return
        if CRUDPaqueteTuristico.eliminar(id_paquete):
            print("Paquete eliminado exitosamente.")
        else:
            print("No se pudo eliminar el paquete.")
    except Exception as error:
        print("Error al eliminar el paquete: {0}".format(error))


def menuPaquetes():
    while True:
        os.system("cls")
        print("\n----Menú de paquetes turísticos----")
        print("1. Agregar paquete")
        print("2. Mostrar todos los paquetes")
        print("3. Mostrar paquetes disponibles")
        print("4. Buscar paquete")
        print("5. Modificar paquete")
        print("6. Eliminar paquete")
        print("0. Volver")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            agregarPaquete()
        elif opcion == "2":
            mostrarPaquetes()
        elif opcion == "3":
            mostrarPaquetes(disponibles=True)
        elif opcion == "4":
            buscarPaquete()
        elif opcion == "5":
            modificarPaquete()
        elif opcion == "6":
            eliminarPaquete()
        elif opcion == "0":
            return
        else:
            print("Tecla inválida. Intente nuevamente.")
            input("Presione Enter para continuar...")