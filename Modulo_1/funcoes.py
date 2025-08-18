#exemplo 
def  saudacao(nome):
    print(f"Ola, {nome}!")  # Imprime uma saudação personalizada

    print("\n Chamando a função saudacao:")
    saudacao("Vitor")
    saudacao("Tomirotte")

    # funcao com retorno
    def  quadrado(numero):
        resultado = numero ** 2  # Calcula o quadrado do número
        return resultado  # Retorna o resultado
    
    print("\n Chamando a função quadrado:")
    resultado_quadrado = quadrado(5)
    print("Resultado da funcao quadrado: ", resultado_quadrado)  # Imprime o resultado do quadrado

    # funcao com parametros
    def soma(numero1, numero2):
     resultado = numero1 + numero2  # Soma os dois números
     return resultado  # Retorna o resultado
    
    