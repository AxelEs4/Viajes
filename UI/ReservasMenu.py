import DAO.CRUDPaqueteTuristico as CRUDPaqueteTuristico
import DAO.CRUDReservas as CRUDReservas
from DTO.Reservas import Reserva
import os

def _leer_id(prompt):
    while True:
        try:
            id_registro = int(input(prompt))
            if id_registro > 0:
                return id_registro
        except ValueError:
            pass
        print("Ingrese un ID numérico mayor que cero.")


def _es_administrador(rol):
    return str(rol or "").strip().upper() in ("ADMIN", "ADMINISTRADOR")


def _obtener_reservas(id_usuario=None, es_admin=False):
    if es_admin:
        return CRUDReservas.consultar_todos()
    if id_usuario is None:
        return CRUDReservas.consultar_todos()
    return CRUDReservas.consultar_por_usuario(id_usuario)


def _mostrar(reservas):
    os.system("cls")
    if not reservas:
        print("No se encontraron reservas.")
        input("Presione Enter para continuar...")
        return
    for reserva in reservas:
        print(
            "ID: {0} | Usuario: {1} ({2}) | Paquete: {3} | Fecha: {4} | "
            "Personas: {5} | Costo: ${6:.2f} | Estado: {7}".format(
                reserva.reserva_id,
                reserva.id_usuario,
                reserva.nombre_usuario or "Nombre no disponible",
                reserva.id_paquete,
                reserva.fecha_reserva,
                reserva.cantidad_personas,
                reserva.costo_final,
                reserva.estado,
            )
        )
        input("Presione Enter para continuar...")


def mostrarReservas(id_usuario=None, rol="CLIENTE"):
    print("----Historial de reservas----")
    try:
        reservas = _obtener_reservas(id_usuario, _es_administrador(rol))
        _mostrar(reservas)
    except Exception as error:
        print("No se pudieron consultar las reservas: {0}".format(error))


def agregarReserva(id_usuario=None):
    os.system("cls")

    try:
        print("----Solicitar reserva----")
        if id_usuario is None:
            id_usuario = _leer_id("Ingrese el ID del usuario: ")
        paquetes = CRUDPaqueteTuristico.consultar_disponibles()
        if not paquetes:
            print("No hay paquetes disponibles.")
            input("Presione Enter para continuar...")
            return
        print("Paquetes disponibles:")
        for paquete in paquetes:
            print(
                "ID: {0} | {1} | Costo por persona: ${2:.2f} | Cupos: {3}".format(
                    paquete.id_paquete,
                    paquete.nombre,
                    paquete.costo_total,
                    paquete.cupos_disponibles,
                )
            )
        id_paquete = _leer_id("Ingrese el ID del paquete: ")
        if id_paquete not in [p.id_paquete for p in paquetes]:
            print("Paquete no disponible o no existe.")
            input("Presione Enter para continuar...")
            return
        cantidad = _leer_id("Ingrese la cantidad de personas: ")
        reserva = Reserva(
            id_usuario=id_usuario,
            id_paquete=id_paquete,
            cantidad_personas=cantidad,
        )
        if CRUDReservas.agregar(reserva):
            print("Reserva registrada exitosamente.")
        else:
            print("No se pudo registrar la reserva.")
    except Exception as error:
        print("Error al registrar la reserva: {0}".format(error))


def _reserva_autorizada(id_reserva, id_usuario=None, es_admin=False):
    if es_admin:
        return CRUDReservas.consultar(id_reserva)
    if id_usuario is None:
        return None
    for reserva in CRUDReservas.consultar_por_usuario(id_usuario):
        if reserva.reserva_id == id_reserva:
            return reserva
    return None


def modificarReserva(id_usuario=None, rol="ADMIN"):
    es_admin = _es_administrador(rol)
    print("----Modificar reserva----")
    mostrarReservas(id_usuario, rol)
    id_reserva = _leer_id("Ingrese el ID de la reserva a modificar: ")
    try:
        reserva = _reserva_autorizada(id_reserva, id_usuario, es_admin)
        if reserva is None:
            print("Reserva no encontrada o sin permisos para modificarla.")
            input("Presione Enter para continuar...")
            return
        if reserva.estado != "CONFIRMADA":
            print("Solo se pueden modificar reservas confirmadas.")
            input("Presione Enter para continuar...")
            return
        paquetes = CRUDPaqueteTuristico.consultar_disponibles()
        if paquetes:
            print("Paquetes disponibles:")
            for paquete in paquetes:
                print(
                    "ID: {0} | {1} | Costo por persona: ${2:.2f} | Cupos: {3}".format(
                        paquete.id_paquete,
                        paquete.nombre,
                        paquete.costo_total,
                        paquete.cupos_disponibles,
                    )
                )
        valor_paquete = input(
            "Nuevo ID de paquete [{0}]: ".format(reserva.id_paquete)
        ).strip()
        id_paquete = int(valor_paquete) if valor_paquete else reserva.id_paquete
        valor_personas = input(
            "Nueva cantidad de personas [{0}]: ".format(reserva.cantidad_personas)
        ).strip()
        cantidad = int(valor_personas) if valor_personas else reserva.cantidad_personas
        estado = reserva.estado
        if es_admin:
            valor_estado = input(
                "Nuevo estado CONFIRMADA/CANCELADA [{0}]: ".format(reserva.estado)
            ).strip()
            if valor_estado:
                estado = valor_estado

        reserva_modificada = Reserva(
            reserva_id=id_reserva,
            id_usuario=reserva.id_usuario,
            id_paquete=id_paquete,
            fecha_reserva=reserva.fecha_reserva,
            cantidad_personas=cantidad,
            costo_final=reserva.costo_final,
            estado=estado,
        )
        if CRUDReservas.modificar(reserva_modificada):
            print("Reserva modificada exitosamente.")
        else:
            print("No se pudo modificar la reserva.")
    except (TypeError, ValueError) as error:
        print("Datos de reserva no válidos: {0}".format(error))
    except Exception as error:
        print("Error al modificar la reserva: {0}".format(error))


def cancelarReserva(id_usuario):
    print("----Cancelar reserva----")
    os.system("cls")
    try:
        reservas_confirmadas = [
            reserva
            for reserva in CRUDReservas.consultar_por_usuario(id_usuario)
            if reserva.estado == "CONFIRMADA"
        ]
        if not reservas_confirmadas:
            print("No hay reservas para cancelar.")
            input("Presione Enter para continuar...")
            return

        print("----Reservas confirmadas----")
        _mostrar(reservas_confirmadas)
        id_reserva = _leer_id("Ingrese el ID de la reserva a cancelar: ")
        reserva = _reserva_autorizada(id_reserva, id_usuario)
        if reserva is None:
            print("Reserva no encontrada.")
            input("Presione Enter para continuar...")
            return
        if reserva.estado == "CANCELADA":
            print("La reserva ya está cancelada.")
            input("Presione Enter para continuar...")
            return
        reserva.estado = "CANCELADA"
        if CRUDReservas.modificar(reserva):
            print("Reserva cancelada exitosamente.")
        else:
            print("No se pudo cancelar la reserva.")
    except Exception as error:
        print("Error al cancelar la reserva: {0}".format(error))


def eliminarReserva():
    print("----Eliminar reserva----")
    os.system("cls")
    mostrarReservas(rol="ADMIN")
    id_reserva = _leer_id("Ingrese el ID de la reserva a eliminar: ")
    try:
        if CRUDReservas.consultar(id_reserva) is None:
            print("Reserva no encontrada.")
            return
        confirmacion = input(
            "¿Está seguro de eliminar la reserva {0}? (s/n): ".format(id_reserva)
        ).strip().lower()
        if confirmacion != "s":
            print("Operación cancelada.")
            return
        if CRUDReservas.eliminar(id_reserva):
            print("Reserva eliminada exitosamente.")
        else:
            print("No se pudo eliminar la reserva.")
    except Exception as error:
        print("Error al eliminar la reserva: {0}".format(error))


def menuReservas(id_usuario=None, rol="CLIENTE"):
    es_admin = _es_administrador(rol)
    while True:
        os.system("cls")
        print("\n----Menú de reservas----")
        print("1. Solicitar reserva" if not es_admin else "1. Registrar reserva")
        print("2. Consultar historial" if not es_admin else "2. Consultar todas las reservas")
        if es_admin:
            print("3. Modificar reserva")
            print("4. Eliminar reserva")
        else:
            print("3. Cancelar reserva")
        print("0. Volver")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            agregarReserva(None if es_admin else id_usuario)
        elif opcion == "2":
            mostrarReservas(id_usuario, rol)
        elif opcion == "3" and es_admin:
            modificarReserva(id_usuario, rol)
        elif opcion == "4" and es_admin:
            eliminarReserva()
        elif opcion == "3":
            if id_usuario is None:
                print("Se requiere una sesión de cliente para cancelar reservas.")
            else:
                cancelarReserva(id_usuario)
        elif opcion == "0":
            return
        else:
            print("Tecla inválida. Intente nuevamente.")
            input("Presione Enter para continuar...")