class Anime:
    def __init__(self, nombre, genero, nroEpisodios):
        self.nombre = nombre
        self.genero = genero
        self.__nroEpisodios = nroEpisodios
        self.__episodios = []
a1 = Anime("Naruto", "Accion", 220)
a2 = Anime("Dragon Ball", "Aventura", 153)
print("Se crearon dos objetos de la clase Anime correctamente")
