def add_contato(contatos, nome_contatos="Novo Contato"):
    contato = {"contato": nome_contatos, "favorito": False}
    contatos.append(contato)
    print(f"{nome_contatos} foi adicionado(a)")
    return

def ver_contatos(contatos):
    print("\nLista de contatos")
    for indice, contato in enumerate(contatos, start=1):
        status = "★" if contato["favorito"] else " "
        nome_contatos = contato["contato"]
        print(f"{indice}, [{status}] {nome_contatos}")
    return
def atualizar_contato(contatos, indice_contato, novo_nome_contato):
    indice_contato_ajustado = int(indice_contato) - 1
    if indice_contato_ajustado >= 0 and indice_contato_ajustado < len(contatos):
        contatos[indice_contato_ajustado]["contato"] = novo_nome_contato
        print(f"Contato {indice_contato} atualizado para {novo_nome_contato}")
    return

def remover_contato(contatos, indice_contato):
    indice_contato_ajustado = int(indice_contato) - 1
    if indice_contato_ajustado >= 0 and indice_contato_ajustado < len(contatos):
        contato_removido = contatos.pop(indice_contato_ajustado)
        print(f"Contato {contato_removido['contato']} removido.")
    else:
        print("Indice invalido.")
    return
def marcar_contato_favorito(contatos, indice_contato):
    indice_contato_ajustado = int(indice_contato) - 1
    if indice_contato_ajustado >= 0 and indice_contato_ajustado < len(contatos):
        contatos[indice_contato_ajustado]["favorito"] = True
        print(f"Contato {contatos[indice_contato_ajustado]['contato']} marcado como favorito.")
    else:
        print("Indice invalido.")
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
    elif escolha == "3":
        ver_contatos(contatos)
        indice_contato = input("Digite o numero do contato que deseja atualizar: ")
        novo_nome = input("Digite o novo nome: ")
        atualizar_contato(contatos, indice_contato, novo_nome)
    elif escolha == "4":
        ver_contatos(contatos)
        indice_contato = input("Digite o numero do contato que deseja remover: ")
        indice_contato_ajustado = int(indice_contato) - 1
        if 0 <= indice_contato_ajustado < len(contatos):
            contato_removido = contatos.pop(indice_contato_ajustado)
            print(f"Contato {contato_removido['contato']} removido.")
        else:
            print("Indice invalido.")
    elif escolha == "5":
        ver_contatos(contatos)
        indice_contato = input("Digite o numero do contato que deseja marcar como favorito: ")
        indice_contato_ajustado = int(indice_contato) - 1
        if 0 <= indice_contato_ajustado < len(contatos):
            contatos[indice_contato_ajustado]["favorito"] = True
            print(f"Contato {contatos[indice_contato_ajustado]['contato']} marcado como favorito.")
        else:
            print("Indice invalido.")
    elif escolha == "6":
        print("Saindo do gerenciador de contatos.")
        break

