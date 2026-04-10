from flask import render_template

# VISTA - Solo renderiza plantillas HTML, no contiene lógica de negocio


def render_login():
    return render_template("login.html")


def render_inicio(nombre, correo):
    return render_template("inicio.html", nombre=nombre, correo=correo)


def render_olvide_contrasena():
    return render_template("olvide_contrasena.html")


def render_registro():
    return render_template("registro.html")