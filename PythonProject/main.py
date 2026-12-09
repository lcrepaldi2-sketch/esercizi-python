# calcolo dell'età e verifica della maggiore età

nome=input("come ti chiami?")
anno_nascita=int(input("in che anno sei nato?"))
anno_corrente=2026

eta=anno_corrente-anno_nascita

print("ciao "+nome+", questo anno compi "+str(eta)+" anni")
if eta>18:
    print("sei maggiorenne")
else:
    print("sei minorenne")


