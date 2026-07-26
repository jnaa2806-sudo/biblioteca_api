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

@app.post("/libros")
def agregar_libro():
    datos = request.get_json()
 
    if not datos:
        return jsonify({"error": "Debe enviar información en formato JSON"}), 400
 
    if "titulo" not in datos or "autor" not in datos or "disponible" not in datos:
        return jsonify({"error": "Los campos titulo, autor y disponible son obligatorios"}), 400
 
    if datos["titulo"].strip() == "":
        return jsonify({"error": "El título no puede estar vacío"}), 400
 
    if datos["autor"].strip() == "":
        return jsonify({"error": "El autor no puede estar vacío"}), 400
 
    if type(datos["disponible"]) != bool:
        return jsonify({"error": "El campo disponible debe ser verdadero o falso"}), 400
 
    nuevo_id = max(libros.keys()) + 1
 
    libros[nuevo_id] = {
        "id": nuevo_id,
        "titulo": datos["titulo"],
        "autor": datos["autor"],
        "disponible": datos["disponible"]
    }
 
    return jsonify(libros[nuevo_id]), 201

@app.put("/libros/<int:id>")
def actualizar_disponibilidad(id):
    libro = libros.get(id)
 
    if not libro:
        return jsonify({"error": "Libro no encontrado"}), 404
 
    datos = request.get_json()
 
    if not datos or "disponible" not in datos:
        return jsonify({"error": "Debe enviar el campo disponible"}), 400
 
    if type(datos["disponible"]) != bool:
        return jsonify({"error": "El campo disponible debe ser verdadero o falso"}), 400
 
    libro["disponible"] = datos["disponible"]
 
    return jsonify(libro)

@app.delete("/libros/<int:id>")
def eliminar_libro(id):
    libro = libros.get(id)
 
    if not libro:
        return jsonify({"error": "Libro no encontrado"}), 404
 
    del libros[id]
 
    return jsonify({"mensaje": "Libro eliminado correctamente"})


 
if __name__ == "__main__":
    app.run(debug=True)
