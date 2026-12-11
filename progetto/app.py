import random
from flask import Flask, render_templat
app = Flask(__name__)
lista_pagine = ["Home", "Partita", "Istruzioni"]
Canzoni=[{"titolo": "Die With A Smile", "artista": "Lady Gaga & Bruno Mars", "ascolti": 2500000000},
    {"titolo": "Numb", "artista": "Linkin Park", "ascolti": 2150000000},
    {"titolo": "Espresso", "artista": "Sabrina Carpenter", "ascolti": 2100000000}]
@app.route("/")
def menu():
    return render_template("index.html", pagine=lista_pagine)
@app.route("/gioco")
def gioco():
    scelte = random.sample(Canzoni, 2)
    return render_template("gioco.html", pagine=lista_pagine, canzone1=scelte[0], canzone2=scelte[1])
@app.route("/regole")
def regole():
    return render_template("regole.html", pagine=lista_pagine)
@app.route("/suggerisci")
def suggerisci():
    titolo=request.args.get()
if __name__ == "__main__":
    app.run(debug=True)