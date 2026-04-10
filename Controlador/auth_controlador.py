from flask import Blueprint, request, session, redirect, url_for, flash
from Modelo.Usuario import Usuario
from Vista.auth_vista import (
    render_login,
    render_inicio,
    render_olvide_contrasena,
    render_registro
)

# CONTROLADOR - Recibe peticiones, usa el Modelo y llama a la Vista
auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/", methods=["GET", "POST"])
def login():
    if "usuario" in session:
        return redirect(url_for("auth.inicio"))

    if request.method == "POST":
        correo = request.form.get("correo", "").strip()
        contrasena = request.form.get("contrasena", "")

        usuario = Usuario.verificar_credenciales(correo, contrasena)

        if usuario:
            session["usuario"] = usuario.correo
            session["nombre"] = usuario.nombre
            return redirect(url_for("auth.inicio"))
        else:
            flash("Correo o contraseña incorrectos.", "error")

    return render_login()


@auth_bp.route("/inicio")
def inicio():
    if "usuario" not in session:
        return redirect(url_for("auth.login"))
    return render_inicio(nombre=session["nombre"], correo=session["usuario"])


@auth_bp.route("/cerrar-sesion")
def cerrar_sesion():
    session.clear()
    return redirect(url_for("auth.login"))


@auth_bp.route("/olvide-contrasena")
def olvide_contrasena():
    return render_olvide_contrasena()


@auth_bp.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        correo = request.form.get("correo", "").strip()
        contrasena = request.form.get("contrasena", "")
        nombre = request.form.get("nombre", "").strip()

        exito = Usuario.registrar(correo, contrasena, nombre)

        if exito:
            flash("Cuenta creada exitosamente. Inicia sesión.", "exito")
            return redirect(url_for("auth.login"))
        else:
            flash("El correo ya está registrado.", "error")

    return render_registro()