class Usuario:
    def __init__(
        self,
        nombre=None,
        apellido=None,
        correo=None,
        username=None,
        telefono=None,
        clave_hash=None,
        rol=None,
        id_usuario=None,
        fecha_registro=None,
    ):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.apellido = apellido
        self.correo = correo
        self.username = username
        self.telefono = telefono
        self.clave_hash = clave_hash
        self.rol = rol
        self.fecha_registro = fecha_registro
