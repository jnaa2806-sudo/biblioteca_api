from flask import Flask, jsonify, request
 
app = Flask(__name__)
 
libros = {
    101: {"id": 101, "titulo": "Clean Code", "autor": "Robert C. Martin", "disponible": True},
    102: {"id": 102, "titulo": "Python Crash Course", "autor": "Eric Matthes", "disponible": True},
    103: {"id": 103, "titulo": "Design Patterns", "autor": "GoF", "disponible": False}
}
 
 
@app.get("/")
def inicio():
    return jsonify({
        "mensaje": "API REST de Biblioteca Universitaria",
        "version": "1.0",
        "endpoints": [
            "GET /libros",
            "GET /libros/<id>",
            "POST /libros",
            "PUT /libros/<id>",
            "DELETE /libros/<id>"
        ]
    })

@app.get("/libros")
def obtener_libros():
    return jsonify(list(libros.values()))

@app.get("/libros/<int:id>")
def obtener_libro(id):
    libro = libros.get(id)
    if libro:
        return jsonify(libro)
 
    return jsonify({"error": "Libro no encontrado"}), 404


 
 
if __name__ == "__main__":
    app.run(debug=True)
