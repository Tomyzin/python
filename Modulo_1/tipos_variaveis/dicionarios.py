# criando um dicionario de exemplo
pessoa = {"nome": "Vitor", "idade": 18, "cidade": "São Paulo"}

#exibindo o dicionario
print("Dicionário de exemplo:", pessoa)  # Imprime o dicionário completo

#acessando valores por chaves
print("Nome:", pessoa["nome"])  # Imprime o valor associado à chave "nome"
print("Idade:", pessoa["idade"])  # Imprime o valor associado à chave "idade"
print("Cidade:", pessoa["cidade"])  # Imprime o valor associado à chave "cidade"

pessoa["sobrenome"] = "Tomirotte" 
print("sobrenome:", pessoa["sobrenome"])

pessoa["idade"] = 19  # Modificando o valor associado à chave "idade"
print("Idade atualizada:", pessoa["idade"])  # Imprime o valor atualizado

# removendo um par chave valor
del pessoa["sobrenome"]  # Remove o par chave-valor "sobrenome"
print("Dicionário após remoção do sobrenome:", pessoa)  # Imprime o dicionário após a remoção

#metodos de dicionario

#metodo keys

chaves = list(pessoa.keys()) # Obtém todas as chaves do dicionário
print("Chaves do dicionário:", chaves)  # Imprime as chaves
print("primeira chave:", (chaves)[0])  # Imprime a primeira chave

#metodo values

valores = list(pessoa.values())  # Obtém todos os valores do dicionário
print("Valores do dicionário:", valores)  # Imprime os valores
print("primeiro valor:", valores[0])  # Imprime o primeiro valor

#metodo items

itens = list(pessoa.items())
print("Itens do dicionário:", itens)  # Imprime os pares chave-valor
print("primeiro item:", (itens)[0][1])  # Imprime o primeiro par chave-valor
