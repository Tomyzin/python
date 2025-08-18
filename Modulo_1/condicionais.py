# if, elif e else

#exemplo de if

idade = input("Digite sua idade: ")
idade = int(idade)  # Convertendo a entrada para um número inteiro


print("exemplo de comando if")
if idade >= 18:
    print("Você é maior de idade.")  # Imprime se a condição for verdadeira


if idade == 19:
    print("Você tem 19 anos.")  # Imprime se a condição for verdadeira

if idade < 18:
    print("Você é menor de idade.")  # Imprime se a condição for verdadeira

if idade != 10:
    print("Você não tem 10 anos.")  # Imprime se a condição for verdadeira

#elif e else

if idade >= 18:
    print("Você é maior de idade.")  # Imprime se a condição for verdadeira
elif idade >= 12 <= 17:
    print("Você é adolescente.")
else:
    print("Você é menor de idade.")

#if e else em uma linha
mensagem = "pode tirar a carteira de motorista" if idade >= 18 else "não pode tirar a carteira de motorista"
print(mensagem)  # Imprime a mensagem baseada na condição