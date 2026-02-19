class juego:
    def __init__(self, nombre):
        self.nombre = nombre
        self.puntuacion = 0
        self.nivel = 1

jugador=juego(input("Ingrese el nombre del jugador: "))
print(f"Bienvenido {jugador.nombre} al juego!")



   
