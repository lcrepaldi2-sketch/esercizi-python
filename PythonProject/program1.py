
# CREAZIONE MENU' DELLA LISTA DELLA SPESA
#import tkinter as tk
#finestra=tk.Tk()
#finestra.title("L I S T A   D E L L A   S P E S A")
#finestra.geometry("500x500")

#finestra.mainloop()

from colorama import Fore, Style, init

def menu():
    print("")
    print(Fore.CYAN + "G E S T I O N E   S P E S A")
    print(Fore.LIGHTWHITE_EX +"1. Aggiungi prodotto")
    print("2. Mostra lista e totale")
    print("3. Elimina prodotto")
    print("4. Esci")
    print("")

def aggiungi_prodotto(carrello):
    nome=input("Inserisci il nome del prodotto: ").strip()
    if nome in carrello:
        print("Prodotto già presente nella lista")
    else:
        while True:
            prezzo = input("Inserisci il prezzo del prodotto: ").replace(",", ".")
            try:
                valore=float(prezzo)
                if not(valore):
                    print("Inserisci un prezzo valido")
                else:
                    if valore < 0:
                        print("Il prezzo non può essere negativo")
                    else:
                        carrello.append(nome)
                        return
            except ValueError:
                print("Errore: inserisci un prezzo valido")

def mostra_lista(carrello):
    print("Ecco la lista della spesa: ")
    for ind in enumerate(carrello, start=1):
        print(str(ind))

def rimuovi_prodotto(carrello):
    articolo=input("Seleziona il prodotto da rimuovere: ").strip()
    if articolo in carrello:
        carrello.remove(articolo)
        print("prodotto rimosso dalla lista")
    else:
        print("prodotto non presente nella lista")

def main():
    lista_spesa=[]

    while True:
        menu()
        opzione = input("Seleziona un'opzione tra le seguenti: ")
        match opzione:
            case "1":
                aggiungi_prodotto(lista_spesa)
            case "2":
                if not(lista_spesa):
                    print("La lista della spesa è vuota")
                else:
                    mostra_lista(lista_spesa)
            case "3":
                if not(lista_spesa):
                    print("La lista della spesa è vuota")
                else:
                    rimuovi_prodotto(lista_spesa)
            case "4":
                break
            case _:
                print("Opzione non valida")


# programma principale
main()

