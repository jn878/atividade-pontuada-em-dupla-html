
from flask import Flask, render_template

app = Flask(__name__)



@app.route("/")
def home():
    return render_template("home.html")

@app.route("/servicos")
def servicos():
    return render_template("servicos.html")

@app.route("/parcerias")
def parcerias():
    return render_template("parcerias.html")

@app.route("/sobre")
def sobre():
    return render_template("sobre.html")



if __name__ == '__main__':
    app.run(debug=True)