from flask import Flask, jsonify 
from Models import db, Prueba

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database/prueba.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False 
db.init_app(app) # con el init_app sabe a que base se tiene que conectar, 
                 # con esto se vincula el conector con la aplicación, 
                 # el db se puede ver como un tunel que conecta la aplicación
                 #  que se está conectando de flask con la base de datos
                 
@app.route("/")
def pj():
    return "<h1> Bienvenido al Poder Judicial  </h1>"


@app.route("/api/prueba")
def getPrueba():
    try:
        expedientes = Prueba.query.all()
        print (expedientes) #esto es para que apareza la lista en la consola
        
        toReturn = [expediente.serialize() for expediente in expedientes]
        
        return jsonify(toReturn), 200
    
    except Exception as e:
        print("[SERVER]: Error", e)
        return jsonify({"mge": "Ha ocurrido un error"}), 500
    return "<h1> Obtener </h1>"
    


if __name__ == "__main__":
    app.run(host="127.0.0.1", debug=True, port=4000) #no se recomienda usar debug=True en producción, ya que puede exponer informacón sensible y permitir acceso al depurador interactivo