def add_contato(contatos, nome_contatos="Novo Contato"):
    contato = {"contato": nome_contatos, "favorito": False}
    contatos.append(contato)
    print(f"{nome_contatos} foi favoritado(a)")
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
        nome_contato = input("Digite o nome do contato: ")
        add_contato(contatos, nome_contato)
