# MODELO - Representa los datos y la lógica de negocio


class Usuario:
    # Base de datos simulada (reemplaza con SQLAlchemy en producción)
    _usuarios = {
        "usuario@correo.com": {
            "contrasena": "contraseña123",
            "nombre": "Usuario Demo"
        }
    }

    def __init__(self, correo, nombre):
        self.correo = correo
        self.nombre = nombre

    @classmethod
    def buscar_por_correo(cls, correo):
        """Devuelve un Usuario si existe, o None."""
        datos = cls._usuarios.get(correo)
        if datos:
            return cls(correo=correo, nombre=datos["nombre"])
        return None

    @classmethod
    def verificar_credenciales(cls, correo, contrasena):
        """Verifica correo y contraseña. Devuelve el Usuario o None."""
        datos = cls._usuarios.get(correo)
        if datos and datos["contrasena"] == contrasena:
            return cls(correo=correo, nombre=datos["nombre"])
        return None

    @classmethod
    def registrar(cls, correo, contrasena, nombre):
        """Registra un nuevo usuario. Devuelve True si fue exitoso."""
        if correo in cls._usuarios:
            return False
        cls._usuarios[correo] = {"contrasena": contrasena, "nombre": nombre}
        return True