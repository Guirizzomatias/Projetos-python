def contador(frase):
    lista=frase.split()
    vogais=0
    letras=0
    consoantes=0
    palavras=len(lista)
    tamanho=0
    maior=""
    for item in lista:
        if len(item)> tamanho:
            maior=item
            tamanho=len(item)
    for item in frase:
        if item.isalpha():
                letras+=1    
        if item in ["a","e","i","o","u"]:
                vogais+=1
        elif item.isalpha():
                consoantes+=1 
    return consoantes, vogais, letras, palavras, maior 
while True:
    print("===================")
    print("ESTUDO DE FRASES")
    print("===================")
    frase=input("Qual a palavra deseja utilizar?").lower()
    consoantes, vogais, letras, palavras, maior = contador(frase) 
    print(f"essa frase tem {palavras} palavras")
    print(f"a maior palavra dessa frase é {maior} e tem {len(maior)} letras")  
    print(f"essa frase tem {vogais} vogais")
    print(f"essa frase tem {consoantes} consoantes")
    print(f"essa frase tem {letras} letras")

    resp=input("Deseja continuar? S/N  ").strip().upper()
    if resp=="N":
        print("Finalizando programa")
        break