class Reserva:
    def __init__(self, reserva_id=None, id_usuario=None, id_paquete=None,
                 fecha_reserva=None, cantidad_personas=1, costo_final=0,
                 estado="CONFIRMADA", nombre_usuario=None):
        self._reserva_id = reserva_id
        self._id_usuario = id_usuario
        self._id_paquete = id_paquete
        self._fecha_reserva = fecha_reserva
        self._cantidad_personas = int(cantidad_personas)
        self._costo_final = float(costo_final)
        self._estado = estado
        self._nombre_usuario = nombre_usuario

    @property
    def reserva_id(self):
        return self._reserva_id

    @reserva_id.setter
    def reserva_id(self, valor):
        self._reserva_id = valor

    @property
    def id_usuario(self):
        return self._id_usuario

    @id_usuario.setter
    def id_usuario(self, valor):
        self._id_usuario = valor

    @property
    def id_paquete(self):
        return self._id_paquete

    @id_paquete.setter
    def id_paquete(self, valor):
        self._id_paquete = valor

    @property
    def fecha_reserva(self):
        return self._fecha_reserva

    @fecha_reserva.setter
    def fecha_reserva(self, valor):
        self._fecha_reserva = valor

    @property
    def cantidad_personas(self):
        return self._cantidad_personas

    @cantidad_personas.setter
    def cantidad_personas(self, valor):
        self._cantidad_personas = valor

    @property
    def costo_final(self):
        return self._costo_final

    @costo_final.setter
    def costo_final(self, valor):
        self._costo_final = valor

    @property
    def estado(self):
        return self._estado

    @estado.setter
    def estado(self, valor):
        self._estado = valor

    @property
    def nombre_usuario(self):
        return self._nombre_usuario

    @nombre_usuario.setter
    def nombre_usuario(self, valor):
        self._nombre_usuario = valor
