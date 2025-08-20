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
        print(f"{indice}. [{status}] {nome_contatos}")
    return

def ver_favoritos(contatos):
    print("\nLista de contatos favoritos")
    favoritos = [c for c in contatos if c["favorito"]]  # filtra apenas os favoritos
    if not favoritos:
        print("Nenhum contato marcado como favorito.")
    else:
        for indice, contato in enumerate(favoritos, start=1):
            print(f"{indice}. [★] {contato['contato']}")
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
        contato = contatos[indice_contato_ajustado]
        # Alterna o favorito (liga/desliga)
        contato["favorito"] = not contato["favorito"]
        status = "favorito" if contato["favorito"] else "não favorito"
        print(f"Contato {contato['contato']} agora está marcado como {status}.")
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
    print("5. Marcar/Desmarcar favorito")
    print("6. Ver apenas favoritos")
    print("7. Sair")
    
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
        remover_contato(contatos, indice_contato)
    elif escolha == "5":
        ver_contatos(contatos)
        indice_contato = input("Digite o numero do contato que deseja marcar/desmarcar favorito: ")
        marcar_contato_favorito(contatos, indice_contato)
    elif escolha == "6":
        ver_favoritos(contatos)
    elif escolha == "7":
        print("Saindo do gerenciador de contatos.")
        break
