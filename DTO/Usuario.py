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
        self._id_usuario = id_usuario
        self._nombre = nombre
        self._apellido = apellido
        self._correo = correo
        self._username = username
        self._telefono = telefono
        self._clave_hash = clave_hash
        self._rol = rol
        self._fecha_registro = fecha_registro

    @property
    def id_usuario(self):
        return self._id_usuario

    @id_usuario.setter
    def id_usuario(self, valor):
        self._id_usuario = valor

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        self._nombre = valor

    @property
    def apellido(self):
        return self._apellido

    @apellido.setter
    def apellido(self, valor):
        self._apellido = valor

    @property
    def correo(self):
        return self._correo

    @correo.setter
    def correo(self, valor):
        self._correo = valor

    @property
    def username(self):
        return self._username

    @username.setter
    def username(self, valor):
        self._username = valor

    @property
    def telefono(self):
        return self._telefono

    @telefono.setter
    def telefono(self, valor):
        self._telefono = valor

    @property
    def clave_hash(self):
        return self._clave_hash

    @clave_hash.setter
    def clave_hash(self, valor):
        self._clave_hash = valor

    @property
    def rol(self):
        return self._rol

    @rol.setter
    def rol(self, valor):
        self._rol = valor

    @property
    def fecha_registro(self):
        return self._fecha_registro

    @fecha_registro.setter
    def fecha_registro(self, valor):
        self._fecha_registro = valor
