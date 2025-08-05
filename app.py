from flask import Flask, render_template, request
import sqlite3
import webbrowser  

app = Flask(__name__)

@app.route("/")
def inicio():
    conexion = sqlite3.connect("libros.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM libros")
    recomendados = cursor.fetchall()
    cursor.execute("SELECT DISTINCT genero FROM libros")
    categorias = [fila[0] for fila in cursor.fetchall()]
    conexion.close()
    return render_template("Inicio.html", recomendados=recomendados, categorias=categorias)

@app.route("/libros")
def libros():
    genero = request.args.get("genero")  # Captura ?genero=Romance o lo que venga

    conexion = sqlite3.connect("libros.db")
    cursor = conexion.cursor()

    if genero:
        cursor.execute("SELECT * FROM libros WHERE genero = ?", (genero,))
    else:
        cursor.execute("SELECT * FROM libros")
    
    libros = cursor.fetchall()
    cursor.execute("SELECT DISTINCT genero FROM libros")
    categorias = [fila[0] for fila in cursor.fetchall()]
    conexion.close()

    return render_template("Libros.html", libros=libros, categorias=categorias)

if __name__ == "__main__":
    url = "http://127.0.0.1:5000"
    print("Iniciando servidor Flask en:", url)
    webbrowser.open(url)
    app.run(debug=True)
