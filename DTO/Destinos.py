class Destino:
    def __init__(self, nombre="", descripcion="", actividades="", costo_base=0,
                 disponibilidad=True, destino_id=None):
        self._destino_id = destino_id
        self._nombre = nombre
        self._descripcion = descripcion
        self._actividades = actividades
        self._costo_base = float(costo_base)
        self._disponibilidad = bool(disponibilidad)

    @property
    def destino_id(self):
        return self._destino_id

    @destino_id.setter
    def destino_id(self, valor):
        self._destino_id = valor

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        self._nombre = valor

    @property
    def descripcion(self):
        return self._descripcion

    @descripcion.setter
    def descripcion(self, valor):
        self._descripcion = valor

    @property
    def actividades(self):
        return self._actividades

    @actividades.setter
    def actividades(self, valor):
        self._actividades = valor

    @property
    def costo_base(self):
        return self._costo_base

    @costo_base.setter
    def costo_base(self, valor):
        self._costo_base = valor

    @property
    def disponibilidad(self):
        return self._disponibilidad

    @disponibilidad.setter
    def disponibilidad(self, valor):
        self._disponibilidad = valor