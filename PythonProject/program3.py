#VERIFICA NUMERO PRIMO
numero=int(input("Inserisci un numero: "))

if numero>1:
    for i in range(2,numero):
        print("entra")
        if numero%i==0:
            print(f"il numero {numero} non e' un numero primo")
            break
    else:
        print(f"Il numero {numero} e' un numero primo")
else:
    print(f"Il numero {numero} non è un numero primo")

