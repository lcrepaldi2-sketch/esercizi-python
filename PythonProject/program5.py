#DEFINIZIONE DI UNA CLASSE
class Cane:

#METODO COSTRUTTORE
    def __init__(self,nome,razza):
        self.nome = nome
        self.razza = razza

#METODO PER FARE ABBAIARE IL CANE
    def abbaia(self):
        print(f"{self.nome} abbaia!")

def main():
    mio_cane=Cane("Boston George","Labrador")
    mio_cane.abbaia()

main()

