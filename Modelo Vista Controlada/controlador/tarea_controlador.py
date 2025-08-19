from flask import render_template, request, redirect, url_for
from modelo.tarea import Tarea


# funcion va a manejar la virtualizacion de todas las tareas
def listar_tareas():

    # renderizamos una vista html y le entregamos la info a tabajar bajo el alias tareas
    return render_template("tareas.html", tareas=Tarea.listar())



def agregar_tarea():
    # obtener la informacion del nombre la tarea desde la vista
    titulo = request.form.get("titulo")

    # solamente vamos agregar la tarea si se proporcionó la informacion
    if titulo: 
        Tarea.agregar(titulo)

    return redirect(url_for("listar"))