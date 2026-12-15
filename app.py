from flask import Flask, request, redirect, session, make_response

app = Flask(__name__)
app.secret_key = "P4tat4asc0nK3tchup"

USUARIO = "user"
CONTRASENA = "superduper-s4v3"

@app.route("/")
def index():
    return '<a href="/login">Entrar</a>'

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form.get("user") == USUARIO and request.form.get("pass") == CONTRASENA:
            session["usuario"] = USUARIO
            return redirect("/perfil")
        return "Credenciales incorrectas", 401
    return '''
        <form method="post">
            Usuario: <input name="user"><br>
            Contraseña: <input name="pass" type="password"><br>
            <input type="submit" value="Entrar">
        </form>
    '''

@app.route("/perfil")
@app.route("/perfil/<path:extra>")
def perfil(extra=None):
    if "usuario" not in session:
        return "No has iniciado sesión", 401
    resp = make_response(f"""
        <h1>Perfil privado de {session['usuario']}</h1>
        <p>DNI: 12345678A</p>
        <p>Tarjeta: 4111-1111-1111-1111</p>
        <p>Token de sesión interno: TOK-98213-SECRETO</p>
    """)
    return resp

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
