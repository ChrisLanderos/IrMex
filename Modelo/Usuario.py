from extensions import db, bcrypt

class Usuario(db.Model):
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    correo = db.Column(db.String(150), unique=True, nullable=False)
    contrasena = db.Column(db.String(255), nullable=False)
    tiene_rostro = db.Column(db.Boolean, default=False)
    rostro_encoding = db.Column(db.Text, nullable=True)
    creado_en = db.Column(db.DateTime, server_default=db.func.now())

    @classmethod
    def buscar_por_correo(cls, correo):
        return cls.query.filter_by(correo=correo).first()

    @classmethod
    def verificar_credenciales(cls, correo, contrasena):
        usuario = cls.buscar_por_correo(correo)
        if usuario and bcrypt.check_password_hash(usuario.contrasena, contrasena):
            return usuario
        return None

    @classmethod
    def registrar(cls, correo, contrasena, nombre):
        if cls.buscar_por_correo(correo):
            return False
        contrasena_encriptada = bcrypt.generate_password_hash(contrasena).decode("utf-8")
        nuevo_usuario = cls(nombre=nombre, correo=correo, contrasena=contrasena_encriptada)
        db.session.add(nuevo_usuario)
        db.session.commit()
        return True