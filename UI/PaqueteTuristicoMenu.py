import DAO.CRUDPaqueteTuristico as CRUDPaqueteTuristico
from DTO.PaqueteTuristico import PaqueteTuristico
from Utils.Validaciones import validar_ids_destinos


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
            if not ids:
                print("Ingrese al menos un ID de destino.")
                continue
            return validar_ids_destinos(ids)
        except ValueError as error:
            print("Lista de destinos no válida: {0}".format(error))


def _mostrar(paquetes):
    if not paquetes:
        print("No se encontraron paquetes turísticos.")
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
    print("----Lista de paquetes turísticos----")
    try:
        paquetes = (
            CRUDPaqueteTuristico.consultar_disponibles()
            if disponibles
            else CRUDPaqueteTuristico.consultar_todos()
        )
        _mostrar(paquetes)
    except Exception as error:
        print("No se pudieron consultar los paquetes: {0}".format(error))


def buscarPaquete():
    print("----Buscar paquete turístico----")
    id_paquete = _leer_entero("Ingrese el ID del paquete: ")
    try:
        paquete = CRUDPaqueteTuristico.consultar(id_paquete)
        if paquete:
            _mostrar([paquete])
        else:
            print("Paquete no encontrado.")
    except Exception as error:
        print("No se pudo consultar el paquete: {0}".format(error))


def agregarPaquete():
    print("----Agregar paquete turístico----")
    nombre = input("Ingrese el nombre del paquete: ").strip()
    fecha_inicio = input("Ingrese la fecha de inicio (AAAA-MM-DD): ").strip()
    fecha_fin = input("Ingrese la fecha de término (AAAA-MM-DD): ").strip()
    cupos = _leer_entero("Ingrese los cupos disponibles: ", minimo=0)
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


def modificarPaquete():
    print("----Modificar paquete turístico----")
    mostrarPaquetes()
    id_paquete = _leer_entero("Ingrese el ID del paquete a modificar: ")
    try:
        existente = CRUDPaqueteTuristico.consultar(id_paquete)
        if not existente:
            print("Paquete no encontrado.")
            return

        nombre = input("Nuevo nombre [{0}]: ".format(existente.nombre)).strip()
        fecha_inicio = input(
            "Nueva fecha de inicio [{0}]: ".format(existente.fecha_inicio)
        ).strip()
        fecha_fin = input(
            "Nueva fecha de término [{0}]: ".format(existente.fecha_fin)
        ).strip()
        cupos = _leer_entero(
            "Nuevos cupos disponibles [{0}]: ".format(existente.cupos_disponibles),
            minimo=0,
            actual=existente.cupos_disponibles,
        )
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
            fecha_inicio=fecha_inicio or existente.fecha_inicio,
            fecha_fin=fecha_fin or existente.fecha_fin,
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
    print("----Eliminar paquete turístico----")
    mostrarPaquetes()
    id_paquete = _leer_entero("Ingrese el ID del paquete a eliminar: ")
    try:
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
            print("Opción no válida.")