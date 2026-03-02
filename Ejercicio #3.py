class Instrumento:
    def __init__(self, nombre, material, tipo):
        self.__nombre = nombre
        self.__material = material
        self.__tipo = tipo
    def toString(self):
        return"Nombre: " + str(self.__nombre) + "\n" + \
                       "Material: " + str(self.__material) + "\n" + \
                       "Tipo: " + str(self.__tipo)
    def getNombre(self):
        return self.__nombre
    def getMaterial(self):
        return self.__material
    def getTipo(self):
        return self.__tipo
    def setNombre(self, nombre):
        self.__nombre = nombre
    def setMaterial(self, material):
        self.__material = material
    def setTipo(self, tipo):
        self.__tipo = tipo
i1 = Instrumento("Zampoña", "Madera", "Viento")
print(i1.toString())
i1.setTipo("Aerofono")
print("Nuevo tipo: ", i1.getTipo())
