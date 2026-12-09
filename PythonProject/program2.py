
#CREAZIONE FINESTRA CON PULSANTE
import tkinter as tk
from tkinter import messagebox, Text

def aggiungi_prodotto(event):
    prodotto=campo_testo.get().strip()
    if prodotto:
        lista_box.insert(tk.END, prodotto)
    else:
        messagebox.showinfo("Prodotto", "Prodotto non valido")


#configurazione finestra principale
finestra=tk.Tk()
finestra.title("GESTIONE DELLA SPESA")
finestra.geometry("500x500")
finestra.resizable(False,False)
finestra.configure(background="green")

#titolo con font personalizzato
titolo=tk.Label(finestra,
                text="LA MIA LISTA DELLA SPESA",
                font=("Arial", 20, "bold"),)
titolo.pack(fill=tk.X)

#frame di inserimento
campo_testo=tk.Entry(finestra, font=("Arial", 12), width=30)
campo_testo.pack()
campo_testo.pack(expand="yes")
campo_testo.bind("<Return>", aggiungi_prodotto)

btn=tk.Button(campo_testo,
              text="Aggiungi prodotto",
              font=("Arial", 12), width=30)
btn.pack()

finestra.mainloop()