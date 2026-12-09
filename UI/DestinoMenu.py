import DAO.CRUDDestinos as CRUDDestinos
from DTO.Destinos import Destino
from Utils.Validaciones import validar_costo


def _leer_id(prompt):
    while True:
        try:
            id_destino = int(input(prompt))
            if id_destino > 0:
                return id_destino
        except ValueError:
            pass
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
        if validar_costo(costo):
            return costo
        print("El costo debe ser mayor que cero.")


def _mostrar(destinos):
    if not destinos:
        print("No se encontraron destinos.")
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
    print("----Lista de destinos disponibles----" if disponibles else "----Lista de destinos----")
    try:
        destinos = (
            CRUDDestinos.consultar_disponibles()
            if disponibles
            else CRUDDestinos.consultar_todos()
        )
        _mostrar(destinos)
    except Exception as error:
        print("No se pudieron consultar los destinos: {0}".format(error))


def buscarDestino():
    print("----Buscar destino----")
    id_destino = _leer_id("Ingrese el ID del destino: ")
    try:
        destino = CRUDDestinos.consultar(id_destino)
        if destino:
            _mostrar([destino])
        else:
            print("Destino no encontrado.")
    except Exception as error:
        print("No se pudo consultar el destino: {0}".format(error))


def agregarDestino():
    print("----Agregar destino----")
    nombre = input("Ingrese el nombre del destino: ").strip()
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
    print("----Modificar destino----")
    mostrarDestinos()
    id_destino = _leer_id("Ingrese el ID del destino a modificar: ")
    try:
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
    print("----Eliminar destino----")
    mostrarDestinos()
    id_destino = _leer_id("Ingrese el ID del destino a eliminar: ")
    try:
        if CRUDDestinos.consultar(id_destino) is None:
            print("Destino no encontrado.")
            return
        confirmacion = input(
            "¿Está seguro de eliminar el destino {0}? (s/n): ".format(id_destino)
        ).strip().lower()
        if confirmacion != "s":
            print("Operación cancelada.")
            return
        if CRUDDestinos.eliminar(id_destino):
            print("Destino eliminado exitosamente.")
        else:
            print("No se pudo eliminar el destino.")
    except Exception as error:
        print("Error al eliminar el destino: {0}".format(error))


def menuDestinos():
    while True:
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
            print("Opción no válida.")