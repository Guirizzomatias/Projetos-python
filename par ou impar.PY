while True:
    print("====================")
    print("ESCOLHA UM NUMERO:")
    print("====================")
    try:
        num=int(input (""))
    except:
        print("Digite um valor valido")
        continue
    if num%2==0:
        print("Esse numero é par")
    else:
        print("Esse numero é impar")
    print("Deseja tentar novamente?  S/N")
    Resp=input("")
    if Resp==("N"):
        break
print("finalizando programa")   