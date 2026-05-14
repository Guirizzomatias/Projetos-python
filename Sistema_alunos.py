import json
def adicionar_aluno(nome,nota1,nota2,nota3):

    alunos[nome]=[]
    alunos[nome].append(nota1)
    alunos[nome].append(nota2)
    alunos[nome].append(nota3)
alunos={}
while True:
    nota1=0
    nota2=0
    nota3=0
    print("=============================")
    print("     escolinha do Guizzin    ")
    print("=============================")
    print("LOGIN:")
    login=input("")
    print("SENHA:")
    senhasist=int(input(""))
    with open("dados.json", "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)
        for usuario,senha in dados.items():
            if login==usuario and senhasist==senha:
                print(f"Bem vindo {usuario}!")
                continue
    print("Oque deseja fazer?")
    print("[A] Adicionar aluno [B] Retirar aluno")
    print("[C] Lista de alunos [D] Encerrar")
    escolha=input("").upper()
    if escolha=="A":
        nome=input("Qual o nome do aluno?")
        nota1=int(input("qual a primeira nota do aluno?"))
        nota2=int(input("qual a segunda nota do aluno?"))
        nota3=int(input("qual a terceira nota do aluno?"))
        adicionar_aluno(nome,nota1,nota2,nota3)
        continue
    if escolha=="B":
        apagar=input("Qual o nome do aluno que deseja apagar?")
        alunos.pop(apagar)
        continue
    if escolha=="C":
        for nome in alunos:
            n1=alunos[nome][0]
            n2=alunos[nome][1]
            n3=alunos[nome][2]
            media=(n1+n2+n3)/3
            if media>=7: situacao="Aprovado"
            elif media>=5:situacao="Recuperação"
            elif media<5:situacao="Reprovado"
            print(f"Aluno: {nome} Média: {media:.2f} Situação:{situacao}") 
            continue  
    if escolha=="D":
        print("encerrando programa")
        break


