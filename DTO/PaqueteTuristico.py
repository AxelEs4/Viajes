class PaqueteTuristico:
    def __init__(self, nombre, fecha_inicio, fecha_fin, costo_total, cupos_disponibles, destinos=None, id_paquete=None):
        self._id_paquete = id_paquete
        self._nombre = nombre
        self._fecha_inicio = fecha_inicio
        self._fecha_fin = fecha_fin
        self._costo_total = float(costo_total)
        self._cupos_disponibles = int(cupos_disponibles)
        self._destinos = destinos if destinos is not None else []

    @property
    def id_paquete(self):
        return self._id_paquete

    @id_paquete.setter
    def id_paquete(self, valor):
        self._id_paquete = valor

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        self._nombre = valor

    @property
    def fecha_inicio(self):
        return self._fecha_inicio

    @fecha_inicio.setter
    def fecha_inicio(self, valor):
        self._fecha_inicio = valor

    @property
    def fecha_fin(self):
        return self._fecha_fin

    @fecha_fin.setter
    def fecha_fin(self, valor):
        self._fecha_fin = valor

    @property
    def costo_total(self):
        return self._costo_total

    @costo_total.setter
    def costo_total(self, valor):
        self._costo_total = valor

    @property
    def cupos_disponibles(self):
        return self._cupos_disponibles

    @cupos_disponibles.setter
    def cupos_disponibles(self, valor):
        self._cupos_disponibles = valor

    @property
    def destinos(self):
        return self._destinos

    @destinos.setter
    def destinos(self, valor):
        self._destinos = valor