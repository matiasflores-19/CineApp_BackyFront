from flask import Flask, render_template, request, redirect
from config import get_connection  # tu función en config.py

app = Flask(__name__)

# Página principal
@app.route("/")
def index():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tickets")
    tickets = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("index.html", tickets=tickets)

@app.route("/comprar", methods=["POST"])
def comprar():
    cliente = request.form["cliente"]
    pelicula = request.form["pelicula"]
    fecha = request.form["fecha"]

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tickets (cliente, pelicula, fecha) VALUES (%s, %s, %s)",
        (cliente, pelicula, fecha)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return redirect("/")


# Cancelar Ticket
@app.route("/cancelar/<int:id>")
def cancelar(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tickets WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect("/")

# Historial por cliente
@app.route("/historial/<cliente>")
def historial(cliente):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tickets WHERE cliente = %s", (cliente,))
    historial = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("historial.html", cliente=cliente, historial=historial)

if __name__ == "__main__":
    app.run(debug=True)

# Mostrar formulario para comprar
@app.route("/comprar", methods=["GET"])
def comprar_form():
    return render_template("comprar.html")



# Formulario para comprar ticket
@app.route("/comprar", methods=["GET"])
def comprar_form():
    return render_template("comprar.html")
