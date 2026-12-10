from DTO.Usuario import Usuario


class Administrador(Usuario):
    def __init__(self, **datos):
        datos.setdefault("rol", "ADMIN")
        super().__init__(**datos)

    def obtener_permisos(self):
        return ["crud_usuarios", "crud_destinos", "crud_paquetes", "crud_reservas"]
