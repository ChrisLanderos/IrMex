from flask import Flask
from Controlador.auth_controlador import auth_bp

app = Flask(__name__)
app.secret_key = "clave_secreta_segura_123"

# Registrar blueprints (controladores)
app.register_blueprint(auth_bp)

if __name__ == "__main__":
    app.run(debug=True)
