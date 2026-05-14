while True:
    print("=============================")
    print("Calculo de situação escolar")
    print("=============================")
    try:
        n1=float(input("Digite a primeira nota:"))
        n2=float(input("Digite a segunda nota:"))
        n3=float(input("Digite a terceira nota:"))
    except:
        print("Digite uma nota valida!")
        continue
    media=(n1+n2+n3)/3
    print(f"a média das notas é: {media:.2f}")
    if media>=7:
        print("APROVADO")
    elif media>=5:
        print ("RECUPERAÇÃO")
    else:
        print("REPROVADO")
    resp=input("Deseja continuar? S/N  ").strip().upper()
    if resp=="N":
        print("Finalizando programa")
        break