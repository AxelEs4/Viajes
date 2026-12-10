class PaquetesDestino:
    def __init__(self, paquete_id, destino_id):
        self._paquete_id = paquete_id
        self._destino_id = destino_id

    @property
    def paquete_id(self):
        return self._paquete_id

    @paquete_id.setter
    def paquete_id(self, valor):
        self._paquete_id = valor

    @property
    def destino_id(self):
        return self._destino_id

    @destino_id.setter
    def destino_id(self, valor):
        self._destino_id = valor