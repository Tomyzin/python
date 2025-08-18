# criando uma tupla de exemplo
minha_tupla = (1, 2, 2, 3, 4,)

print("Minha tupla de exemplo:", minha_tupla)  # Imprime a tupla completa

print(minha_tupla[0])  # Imprime o primeiro elemento
print(minha_tupla[2])  # Imprime o terceiro elemento
print(minha_tupla[-1])  # Imprime o último elemento

#metodo count

contagem = minha_tupla.count(2)  # Conta quantas vezes o número 2 aparece
if contagem >= 2:
    print("O número 2 aparece", contagem, "vezes na tupla.")  # Imprime a contagem
else:
    print("O número 2 não aparece", contagem, "vez na tupla.")  # Mensagem alternativa

    indice = minha_tupla.index(3)  # Encontra o índice do elemento 3
    print("O número 3 está no índice:", indice)  # Imprime o índice