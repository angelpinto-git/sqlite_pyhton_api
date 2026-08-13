from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Prueba(db.Model):
    rowid = db.Column(db.Integer, primary_key=True)
    caratula = db.Column(db.String(200), unique=True, nullable=False)
    numero = db.Column(db.Integer)
    indice = db.Column(db.Integer)

    def __str__(self):
       return "\ncaratula: {}. numero: {}. indice: {} - genio\n".format(
            self.caratula,
            self.numero,
            self.indice
        )

    def serialize(self):
        return {
            "rowid": self.rowid,
            "caratula": self.caratula,
            "numero": self.numero,
            "indice": self.indice
        }
            
    def __repr__(self):
        return f"<Prueba {self.rowid}: {self.caratula}>"    