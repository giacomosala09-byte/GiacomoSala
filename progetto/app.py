from flask import Flask, render_template

app = Flask(__name__)
lista_pagine = ["Home", "Partita", "Istruzioni"]
@app.route("/")
def menu():
    return render_template("index.html", pagine=lista_pagine)
@app.route("/gioco")
def gioco():
    return render_template("gioco.html", pagine=lista_pagine)
@app.route("/regole")
def regole():
    return render_template("regole.html", pagine=lista_pagine)
if __name__ == "__main__":
    app.run(debug=True)