class Televisor:
    def __init__(self, marca=None, resolucion=None, tipo=None):
        self.__marca = marca
        self.__resolucion = resolucion
        self.__tipo = tipo
    def toString(self):
        return "Marca: " + str(self.__marca)+"\n"+\
               "Resolucion: " + str( self.__resolucion)+"\n"+\
               "Tipo: " + str(self.__tipo)
t1 = Televisor("Samsung", 55, "OLED")
t2 = Televisor()
print(t1.toString())
print(t2.toString())
