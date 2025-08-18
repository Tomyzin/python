lista = [1, 2, 3, 4, 5]

for elemento in lista:
    print(elemento)  # Imprime cada elemento da lista

tupla = (1, 2, 3, 4, 5)
for elemento in tupla:
    print(elemento)  # Imprime cada elemento da tupla

pessoa = {"nome": "Vitor", "idade": 18, "cidade": "São Paulo"}
for chave in pessoa.keys():
    print(chave)  # Imprime cada chave e seu valor associado

for valor in pessoa.values():
    print(valor)  # Imprime cada valor associado às chaves

for chave, valor in pessoa.items():
    print(f"{chave}: {valor}")  # Imprime cada chave e seu valor associado

#range(): intervalo numerico

range (0, 10)  # Cria um intervalo de 0 a 9

print(list(range(0, 10)))  # Converte o intervalo em uma lista e imprime

for numero in range(0, 5):
    print(numero)  # Imprime números de 0 a 4
    
    #range() com len()

lista = [1, 2, 3, 4, 5]
for indice in range(0, len(lista)):
    if indice== 3:
        lista[indice] = 5
    else:
        lista[indice] = 0
print(lista)  # Imprime a lista modificada

#enumerate

lista_enumerate = ["a", "b", "c"]
for idice , valor in enumerate(lista_enumerate):
    print(f"Índice: {indice}, Valor: {valor}")  # Imprime o índice e o valor correspondente
    if indice == 1:
        print("Índice 1 encontrado!")  # Verifica se o índice é 1