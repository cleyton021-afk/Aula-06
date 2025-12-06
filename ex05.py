#5 alunos e cada aluno terá 3 notas com sua média calculada: while
i = 1 #i = contador
while i <=5:
    nome = input(f"{i}º Nome: ")
    notas = []
    soma = 0
    for j in range(1,4):
        nota = float(input(f"Digite a {j}ª nota: "))
        notas.append(nota)
        soma += nota
    media = soma / 3
    print(f"\nAluno: {nome}")
    print(f"Notas: {notas}")
    print(f"Média: {media:.2f}\n")
    i = i + 1