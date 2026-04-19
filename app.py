from flask import Flask, render_template, request, jsonify, send_file
import sqlite3
from reportlab.pdfgen import canvas
import io

app = Flask(__name__)

# Crear base de datos
def crear_bd():
    conexion = sqlite3.connect("coordenadas.db")
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS coordenadas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            latitud REAL,
            longitud REAL
        )
    """)

    conexion.commit()
    conexion.close()

crear_bd()

# Página principal
@app.route("/")
def inicio():
    return render_template("index.html")

# Guardar coordenadas
@app.route("/guardar", methods=["POST"])
def guardar():
    datos = request.json

    conexion = sqlite3.connect("coordenadas.db")
    cursor = conexion.cursor()

    for coord in datos:
        cursor.execute(
            "INSERT INTO coordenadas (latitud, longitud) VALUES (?, ?)",
            (coord["lat"], coord["lng"])
        )

    conexion.commit()
    conexion.close()

    return jsonify({"mensaje": "Guardado correctamente"})

# Generar PDF
@app.route("/pdf")
def pdf():
    conexion = sqlite3.connect("coordenadas.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT latitud, longitud FROM coordenadas")
    datos = cursor.fetchall()

    conexion.close()

    buffer = io.BytesIO()
    archivo = canvas.Canvas(buffer)

    archivo.drawString(100, 800, "Reporte de Coordenadas")

    y = 760
    for i, d in enumerate(datos, 1):
        archivo.drawString(
            100,
            y,
            f"{i}. Lat: {d[0]} | Lng: {d[1]}"
        )
        y -= 20

    archivo.save()
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="reporte.pdf",
        mimetype="application/pdf"
    )

if __name__ == "__main__":
    app.run(debug=True)