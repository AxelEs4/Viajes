class Destino:
    def __init__(self, nombre="", descripcion="", actividades="", costo_base=0,
                 disponibilidad=True, destino_id=None):
        self.destino_id = destino_id
        self.nombre = nombre
        self.descripcion = descripcion
        self.actividades = actividades
        self.costo_base = float(costo_base)
        self.disponibilidad = bool(disponibilidad)