#G E S T I O N E   L I B R E R I A

class Libro:
    def __init__(self,titolo,autore):
        self.titolo=titolo
        self.autore=autore
        self.disponibile=True

class Libreria:
    def __init__(self):
        self.libri=[]

    def aggiungi_libro(self,libro):
        self.libri.append(libro)
        print("Il libro " + libro.titolo + " è stato aggiunto alla libreria")

    def presta_libro(self,titolo):
        for libro in self.libri:
            if libro.titolo == titolo:
                if libro.disponibile:
                    libro.disponibile=False
                    print("Il libro è stato prestato")
                else:
                    print("Il libro non è disponibile")
                return
        print("Il libro non è presente in libreria")

    def restituisci_libro(self,titolo):
        for libro in self.libri:
            if libro.titolo == titolo:
                libro.disponibile=True
                print("Il libro è stato restituito")
            return
        print("Il libro non è presente in libreria")

    def elenco_libri(self):
        elenco=False
        for libro in self.libri:
            if libro.disponibile:
                if not(elenco):
                    elenco = True
                    print("ELENCO LIBRI DISPONIBILI")

                print("---> " + libro.titolo)

        if not(elenco):
            print("Nessun elenco disponibile")

def menu_libreria():
    libreria=Libreria()

    while True:
        print("G E S T I O N E   L I B R E R I A")
        print("   1. Aggiungi libro")
        print("   2. Prestare libro")
        print("   3. Restituire libro")
        print("   4. Visualizza libri disponibili")
        print("   5. Esci")

        scelta=input("Seleziona un'opzione: ").strip()

        if scelta == "1":
           titolo=input("Inserisci il titolo del libro: ")
           autore=input("Inserisci l'autore del libro: ")
           libro=Libro(titolo,autore)
           libreria.aggiungi_libro(libro)
        elif scelta == "2":
           titolo=input("Inserisci il titolo del libro da prestare: ")
           libreria.presta_libro(titolo)
        elif scelta == "3":
           titolo=input("Inserisci il titolo del libro da restituire: ")
           libreria.restituisci_libro(titolo)
        elif scelta == "4":
           libreria.elenco_libri()
        else:
           print("Opzione non valida")
           break

menu_libreria()