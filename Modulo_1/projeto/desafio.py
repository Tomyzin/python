def add_contato(contatos, nome_contatos="Novo Contato"):
    contato = {"contato": nome_contatos, "favorito": False}
    contatos.append(contato)
    print(f"{nome_contatos} foi favoritado(a)")
    return

def ver_contatos(contatos):
    print("\nLista de contatos")
    for indice, contato in enumerate(contatos, start=1):
        status = "★" if contato["favorito"] else " "
        nome_contatos = contato["contato"]
        print(f"{indice}, [{status}] {nome_contatos}")
    return







contatos = []

while True:
    print("\nMenu da agenda de contatos:")
    print("1. Adicionar contato")
    print("2. Ver contatos")
    print("3. Atualizar contato")
    print("4. Remover contato")
    print("5. Marcar contato como favorito")
    print("6. Sair")
    
    escolha = input("Digite sua escolha: ")
    if escolha == "1":
        nome_contatos = input("Digite o nome do contato: ")
        add_contato(contatos, nome_contatos)
    elif escolha == "2":
        ver_contatos(contatos)