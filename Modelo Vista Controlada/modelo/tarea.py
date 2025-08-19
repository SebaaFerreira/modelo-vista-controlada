class Tarea: 
    # creamos un arreglo de tareas para simular una base de datos
    _tareas = []

    # cramos un constructor o init de la clase con 2 atributos
    def __init__(self, titulo):
        self.titulo =  titulo
        self.completada = False

    
    @classmethod
    def agregar(cls, titulo):
        # creamos una nueva instancia Tarea
        tarea = Tarea(titulo)
        # agregamos la instancia a la lista o arreglo de tareas
        cls._tareas.append(tarea)

    @classmethod
    def listar(cls):

        # metodo de clase que obtiene todas las tareas y reotrna una lista de ellas
        return cls._tareas


