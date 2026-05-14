pessoas={}
n=0
print("==========")
print("TO DO LIST")
print("==========")
while True:
    respp=input("deseja adicionar uma pessoa? S/N").upper()
    if respp=='S':
        print("Qual o nome da pessoa?")
        pessoa=input("")
        pessoas[pessoa]=[]
        continue
    lista_nomes = list(pessoas.keys())
    for indice,nome in enumerate(lista_nomes,start=1):
        print(f"{indice}-{nome}")
    print("para quem deseja adicionar tarefas?")
    respn=int(input(""))
    nome_escolhido = lista_nomes[respn-1]
    while True:
        print(f"qual atividade você deseja atribuir a {nome_escolhido}")
        tarefa=input("")
        pessoas[nome_escolhido].append(tarefa)
        print("deseja adicionar outra tarefa? S/N")
        resp=input("").upper()
        if resp=="N":
            break
    sair=input("Deseja finalizar o programa? S/N: ").upper()
    if sair == "S":
        break
salvar=input("deseja salvar essa lista? S/N").upper()
if salvar=="S":
    with open("tarefas.txt", "w", encoding="utf-8") as arquivo:

        for nome,tarefas in pessoas.items():
            arquivo.write(f"{nome}\n")
            for tarefa in tarefas:
                arquivo.write(f" - {tarefa}\n")

            arquivo.write("\n")

print("Programa finalizado")