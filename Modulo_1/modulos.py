print("Exemplo de importacao de modulo padrao")
#import math
from math import sqrt

raiz_quadrada = sqrt(25)
print(f"A raiz quadrada de 25 é: {raiz_quadrada}")

print("\nExemplo de criacao e utilizacao de um modulo personalizado")
from meu_modulo import saudacao, dobro

mensagem = saudacao("Vitor")
resultado_dobro = dobro(5)
print(mensagem)
print(f"O dobro de 5 é: {resultado_dobro}")