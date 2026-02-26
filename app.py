from flask import Flask, render_template, request, redirect
import random
import string
import os

app = Flask(__name__)

# -------------------------
# FUNCION PARA GENERAR LICENCIA
# -------------------------
def generar_licencia():
    bloques = []
    for _ in range(4):
        bloque = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
        bloques.append(bloque)
    return "YENSX-" + "-".join(bloques)

# -------------------------
# RUTA PRINCIPAL
# -------------------------
@app.route("/")
def home():
    return redirect("/generador")

# -------------------------
# GENERADOR
# -------------------------
@app.route("/generador", methods=["GET", "POST"])
def generador():
    licencia = None

    if request.method == "POST":
        licencia = generar_licencia()

    return render_template("index.html", licencia=licencia)

# -------------------------
# CORRER APP (local)
# -------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)