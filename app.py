import sqlite3
import os
from flask import Flask, redirect, render_template, request
from flask import send_from_directory
import uuid

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Página inicial
@app.route("/")
def home():
    return render_template("index.html")

# Página do formulário
@app.route("/formulario")
def formulario():
    return render_template("formulario.html")

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

# Receber os dados enviados pelo formulário
@app.route("/enviar", methods=["POST"])
def enviar():
    data = request.form["data"]
    municipio = request.form["municipio"]
    praia = request.form["praia"]
    referencia = request.form.get("referencia", "")
    tipo = request.form["tipo"]
    quantidade = int(request.form["quantidade"])
    morfologia = request.form.getlist("morfologia[]")
    cor = request.form.getlist("cor[]")
    matriz = request.form.getlist("matriz[]")
    zona = request.form.getlist("zona[]")
    ensaio = request.form.get("ensaio", "")
    obs = request.form.get("obs", "")


    for i in range(quantidade):

    if tipo == "Macroplástico" and morfologia[i] not in [
        "Copo",
        "Garrafa",
        "Tampa",
        "Sacola",
        "Canudo",
        "Outra"
    ]:
        return "Erro: morfologia inválida para macroplástico"

    if tipo == "Microplástico" and morfologia[i] not in [
        "Esponja",
        "Fibra",
        "Filamento",
        "Filme",
        "Fragmento",
        "Isopor",
        "Pellet",
        "Outra"
    ]:
        return "Erro: morfologia inválida para microplástico"

    if tipo == "Microplástico":
        if matriz[i] == "Água":
            zona[i] = "Não se aplica"

    else:
        matriz[i] = "Não se aplica"
        zona[i] = "Não se aplica"

    fotos = request.files.getlist("fotos")

    nomes_fotos = []

    for foto in fotos:
        if foto and foto.filename != "":
            extensao = foto.filename.rsplit(".", 1)[1].lower()

            nome_unico = f"{uuid.uuid4()}.{extensao}"

            caminho = os.path.join(
                app.config["UPLOAD_FOLDER"],
                nome_unico
            )

            foto.save(caminho)

            nomes_fotos.append(nome_unico)
    
    # salva no banco
    con = sqlite3.connect("dados.db")
    cur = con.cursor()

    cur.execute("""
INSERT INTO registros (
    data,
    municipio,
    praia,
    ponto_referencia,
    tipo_plastico,
    morfologia,
    cor,
    matriz,
    zona,
    tipo_ensaio,
    quantidade,
    fotos,
    observacoes
)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
""", (
    data,
    municipio,
    praia,
    referencia,
    tipo,
    morfologia,
    cor,
    matriz,
    zona,
    ensaio,
    1,
    ";".join(nomes_fotos),
    obs
))
    
    con.commit()
    con.close()
    return redirect("/registros")

@app.route("/registros")
def registros():
    con = sqlite3.connect("dados.db")
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    cur.execute("SELECT * FROM registros")
    dados = cur.fetchall()

    con.close()

    return render_template("registros.html", registros=dados)

if __name__ == "__main__":
        app.run(debug=True)




