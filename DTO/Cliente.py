from DTO.Usuario import Usuario


class Cliente(Usuario):
    def __init__(self, **datos):
        datos.setdefault("rol", "CLIENTE")
        super().__init__(**datos)

    def obtener_permisos(self):
        return ["ver_destinos", "ver_paquetes", "crear_reserva", "ver_reservas"]
