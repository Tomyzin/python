# Decclaraçao

minha_lista = [1, 2, 3, 4, 5, "Vitor", "Tomirotte", True, False,]

#exibindo lista

print("Minha lista de exemplo:", minha_lista)  # Imprime a lista completa

# Exibindo os elementos da lista

minha_lista[0] = "Python"  # Modificando o primeiro elemento

print("Primeiro elemento:", minha_lista[0])  # Imprime o primeiro elemento
print("Segundo elemento:", minha_lista[1])  # Imprime o segundo elemento
print("Terceiro elemento:", minha_lista[2])  # Imprime o terceiro elemento
print("Quarto elemento:", minha_lista[3])  # Imprime o quarto elemento
print(minha_lista[1:7]) # Exibindo uma parte da lista (do segundo ao sexto elemento)
print(minha_lista[:7]) # Exibindo do início até o sexto elemento
print(minha_lista[1:])  # Exibindo do segundo elemento até o final

#metodos de lista

#metodo append
minha_lista.append(6) 
print("apos append(6):", minha_lista) # Adiciona um novo elemento ao final

#metodo index
indice = minha_lista.index(6)  # Encontra o índice do elemento 6
print("Indice do elemento 6:", indice)  # Imprime o índice do elemento

#metodo insert
minha_lista.insert(2, 10)  # Insere um novo elemento
print("apos insert(2, 10):", minha_lista)  # Imprime a lista após a inserção

#metodo pop
elemento_removido = minha_lista.pop(3)  # Remove o elemento no índice 3
print("Elemento removido:", elemento_removido)  # Imprime o elemento removido
print("apos pop(3):", minha_lista)  # Imprime a lista após a remoção

#metodo remove
minha_lista.remove("Vitor")  # Remove o elemento "Vitor"
print("apos remove(Vitor):", minha_lista)  # Imprime a lista após a remoção

#metodo sort ( nao funciona com tipos mistos de dados como string e inteiro )
minha_lista.sort()  # Ordena a lista
print("apos sort():", minha_lista)  # Imprime a lista ordenada