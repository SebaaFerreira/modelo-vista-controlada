from flask import Flask
from controlador import tarea_controlador

# crear una instancia de flask 
app = Flask(__name__)

# definimos la ruta principal de nuestro servicio
@app.route("/")
def listar():
    return tarea_controlador.listar_tareas()


# este servicio lo satearemos para que solo acepte peticiones POST
@app.route("/agregar", methods=["POST", "GET"])
def agregar():
    return tarea_controlador.agregar_tarea()

if __name__ == "__main__":
    app.run(debug=True)