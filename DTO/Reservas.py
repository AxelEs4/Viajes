class Reserva:
    def __init__(self, reserva_id=None, id_usuario=None, id_paquete=None,
                 fecha_reserva=None, cantidad_personas=1, costo_final=0, estado="CONFIRMADA"):
        self.reserva_id = reserva_id
        self.id_usuario = id_usuario
        self.id_paquete = id_paquete
        self.fecha_reserva = fecha_reserva
        self.cantidad_personas = int(cantidad_personas)
        self.costo_final = float(costo_final)
        self.estado = estado
