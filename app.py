from flask import Flask


app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URL"] = "sqlite:///database\\prueba.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False 


@app.route("/")
def pj():
    return "<h1> Bienvenido al Poder Judicial </h1>"



if __name__ == "__main__":
    app.run(debug=True, port=4000)