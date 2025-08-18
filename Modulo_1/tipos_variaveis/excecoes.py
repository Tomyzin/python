print("Exemplo de captura de excecoes")
while True:
    try:
        numero = int(input("Digite um numero inteiro: "))
        resultado = 10  / numero
    except ValueError as e:
            print(f"erro de value: {e}")
            raise ValueError ("Tipo de variaveis incopatieis")
    except Exception as e:
            print(f"Ocorreu um erro: {e}")
    else:
        print(f"Resultado: {resultado}")
    finally:
        print("Operacao finalizada.")