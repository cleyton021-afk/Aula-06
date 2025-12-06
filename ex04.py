numeros = []#plural vai pra lista
qtde = int(input("Quer testar quantos números: "))
for i in range(qtde):
    numero = int(input(f"Digite o {i+1}º número: "))#singular é por vez
    numeros.append(numero)
print(f"Números digitados: {numeros}")
print(f"Maior número digitado na lista: {max(numeros)}")#Entre {} é uma função e entre () é a variável
print(f"Menor número digitado na lista: {min(numeros)}")#Entre {} é uma função e entre () é a variável
print(f"Soma número digitado na lista: {sum(numeros)}")#Entre {} é uma função e entre () é a variável
print(f"Quantidade de número digitado na lista: {len(numeros)}")#len = ler o tamanho da lista
numeros.sort() #sort = cria uma lista ordenada crescente 
print(f"Número em ordem crescente: {numeros}")#len = ler o tamanho da lista
numeros.sort(reverse=True)# cria uma lista decrescente
print(f"Números em ondem decrescente: {numeros}")

