class arbol:
    def __init__(self, longitudArbol):
        self.longitudArbol = longitudArbol
        self.numeroRamas = 0
        self.ramas=[]

    def crecerArbol(self,longitud):
        self.longitudArbol += longitud

    def nuevaRama(self):
        self.numeroRamas += 1
        self.ramas.append({"rama numero":self.numeroRamas,"long":1})


    def crecerRamas(self,long):
        for rama in self.ramas:
            rama["long"]+= long

    def quitarRama(self,indice):
        self.ramas.pop(indice-1)
        self.numeroRamas -=1

    def info_arbol(self):
        longitud_Arbol = self.longitudArbol
        ramas = self.ramas
        n_ramas = self.numeroRamas

        return f"Longitud {longitud_Arbol}, Nº ramas {n_ramas}, Ramas {ramas}"
