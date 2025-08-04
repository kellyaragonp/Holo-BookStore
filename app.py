from flask import Flask, render_template
import sqlite3
import webbrowser  

app = Flask(__name__)

@app.route("/")
def inicio():
    conexion = sqlite3.connect("libros.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM libros")
    recomendados = cursor.fetchall()

    conexion.close()

    return render_template("Inicio.html", recomendados=recomendados)


@app.route("/libros")
def mostrar_libros():
    conexion = sqlite3.connect("libros.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM libros")
    libros = cursor.fetchall()

    conexion.close()

    return render_template("Libros.html", libros=libros)

if __name__ == "__main__":
    url = "http://127.0.0.1:5000"
    print("Iniciando servidor Flask en:", url)
    webbrowser.open(url) 
    app.run(debug=True)


