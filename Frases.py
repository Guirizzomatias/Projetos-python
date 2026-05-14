while True:
    print("===================")
    print("ESTUDO DE FRASES")
    print("===================")
    frase=input("Qual a palavra deseja utilizar?").lower()
    lista=frase.split()
    vogais=0
    letras=0
    consoantes=0
    palavras=0
    tamanho=0
    maior=""
    for item in lista:
        palavras+=1
        if len(item)> tamanho:
            maior=item
    for item in frase:
        if item.isalpha():
                letras+=1    
        if item in ["a","e","i","o","u"]:
                vogais+=1
        elif item.isalpha():
                consoantes+=1 
    print(f"essa frase tem {palavras} palavras")
    print(f"a maior palavra dessa frase é {maior} e tem {len(maior)} letras")  
    print(f"essa frase tem {vogais} vogais")
    print(f"essa frase tem {consoantes} consoantes")
    print(f"essa frase tem {letras} letras")

    resp=input("Deseja continuar? S/N  ").strip().upper()
    if resp=="N":
        print("Finalizando programa")
        break