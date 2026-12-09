class PaqueteTuristico:
    def __init__(self, nombre, fecha_inicio, fecha_fin, costo_total, cupos_disponibles, destinos=None, id_paquete=None):
        self.id_paquete = id_paquete
        self.nombre = nombre
        self.fecha_inicio = fecha_inicio
        self.fecha_fin = fecha_fin
        self.costo_total = float(costo_total)
        self.cupos_disponibles = int(cupos_disponibles)
        self.destinos = destinos if destinos is not None else []