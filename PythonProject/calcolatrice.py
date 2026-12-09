#CALCOLATRICE

numero1=float(input("Inserisci il primo numero: ").strip())
numero2=float(input("Inserisci il secondo numero: ").strip())
tipo_operazione=(input("Inserisci il tipo operazione (+,-,*,/): "))

def calcolatrice():
    try:
        if not(numero1) or not(numero2):
            print("Inserisci un numero valido")
        elif tipo_operazione=="+":
            risultato=numero1+numero2
        elif tipo_operazione=="-":
            risultato=numero1-numero2
        elif tipo_operazione=="*":
            risultato=numero1*numero2
        elif tipo_operazione=="/":
            risultato=numero1/numero2
        else:
            print("Operazione non valida o non consentita")
            return

        print("Il risultato dell'operazione è: ", risultato)
    except ValueError:
        print("Inserisci un numero valido")

calcolatrice()

