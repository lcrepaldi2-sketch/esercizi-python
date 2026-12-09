#LETTURA FILE INPUT
import csv
from contextlib import nullcontext

file=open("dati.txt","r")
contenuto=file.read()
print(contenuto)
file.close()

#CALCOLO MEDIA MATEMATICA VOTI
somma=0
numero_voti=0
lista_voti=[]
dati={}
studente=""

while not(studente):
    studente = input("Inserisci nome studente: ").strip()
    if(studente):
        break
    else:
        print("Inserisci un nome valido")

while True:
    voto = input("Inserisci il voto o fine per terminare: ").strip()
    if voto == "fine":
        break
    else:
        if voto:
            somma += int(voto)
            lista_voti.append(voto)
            numero_voti += 1
        else:
            print("voto non valido")

media = somma/numero_voti
print(f"La media dei voti è: {media}")
if media >= 6:
    print(f"TEST SUPERATO CON SUCCESSO")
else:
    print(f"TEST NON SUPERATO")

#SCRITTURA FILE OUTPUT TXT
with open("dati.txt","a") as file:
    file.write("\n Per lo studente "+ studente+ " la media dei voti è " + str(media))

#SCRITTURA FILE OUTPUT CSV (FILE CONTENUTI TABELLARI)
dati={studente:media}

with open("studenti.csv","a") as file:
    scrittore_csv=csv.writer(file)
    scrittore_csv.writerow(dati)