while True:
    print("===================")
    print("CONTADOR DE VOGAIS")
    print("===================")
    palavra=input("Qual a palavra deseja utilizar?").lower()
    vogais=0
    consoantes=0
    for letra in palavra:
        if letra in ["a","e","i","o","u"]:
            vogais+=1
        elif letra.isalpha():
            consoantes+=1
    print(f"essa palavra tem {vogais} vogais")
    print(f"essa palavra tem {consoantes} consoantes")
    resp=input("Deseja continuar? S/N  ").strip().upper()
    if resp=="N":
        print("Finalizando programa")
        break