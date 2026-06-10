from flask import Flask,request, jsonify
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)

# Crear base de datos
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///peliculas.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Pelicula(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(50), nullable=False)
    genero = db.Column(db.String(50), nullable=False)
    calificacion = db.Column(db.Float, nullable=False)

    def to_dict(self): #convertir a diccionario
        return {
            "id": self.id,
            "titulo": self.titulo,
            "genero": self.genero,
            "calificacion": self.calificacion
        }


#Rutas
# cuando utilisemos esta ruta
@app.route("/")
def home():
    # Devolver respuesta a travez de {"message":"Bienvenido al sistema de peliculas...!!!"}
    return jsonify({"message":"Bienvenido al sistema de peliculas...!!!"})

#obtiene lista de los peliculas en formato json
@app.route("/peliculas",methods=["GET"])
def get_peliculas():
    peliculas = Pelicula.query.all()
    return jsonify([pelicula.to_dict() for pelicula in peliculas])

#obtener un pelicula en formato json apartir del id
@app.route("/peliculas/<int:id>",methods=["GET"])
def get_pelicula(id):
    obj_pelicula = Pelicula.query.get(id)
    if obj_pelicula:
        return jsonify(obj_pelicula.to_dict())
    else:

        return jsonify({"error":"No existe la pelicula"}),400

#adicion de un regsitro enviada mediante json
@app.route("/peliculas",methods=["POST"])
def add_pelicula():
    data = request.get_json()

    nueva = Pelicula(
        titulo=data["titulo"],
        genero=data["genero"],
        calificacion=data["calificacion"]
    )

    db.session.add(nueva)
    db.session.commit()
    return jsonify(nueva.to_dict()),201

#actualizacion de un registro enviado mediante json y un id
# Actualizar una película
@app.route("/peliculas/<int:id>", methods=["PUT"])
def update_pelicula(id):
    data = request.get_json()
    obj_pelicula = Pelicula.query.get(id)

    if obj_pelicula:
        obj_pelicula.titulo = data.get("titulo", obj_pelicula.titulo)
        obj_pelicula.genero = data.get("genero", obj_pelicula.genero)
        obj_pelicula.calificacion = data.get("calificacion", obj_pelicula.calificacion)

        db.session.commit()
        return jsonify(obj_pelicula.to_dict())
    else:
        return jsonify({"error": "No existe la película"}), 400

#Eliminar pelicula
@app.route("/peliculas/<int:id>",methods=["DELETE"])
def delete_pelicula(id):
    obj_pelicula = Pelicula.query.get(id)

    if obj_pelicula:
        db.session.delete(obj_pelicula)

        db.session.commit()
        return jsonify({"message":"pelicula eliminado"})
    else:

        return jsonify({"error":"No existe pelicula para eliminar"}),400


# Iniciar la aplicion

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)