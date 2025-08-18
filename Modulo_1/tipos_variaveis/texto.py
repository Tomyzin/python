#declaraçao

nome_completo = "Vitor Tomirotte"

nome_completo_aspas = """Vitor 
Tomirotte"""

nome_completo_quebra = "Vitor \
Tomirotte"

nome = "Vitor"
sobrenome = "Tomirotte"
nome_completo = nome + " " + sobrenome

print("Nome completo (1a forma)", nome_completo) #com espaco
print("Nome completo (2a forma)" + nome_completo) #sem espaco
print("Nome completo (3a forma)" + "Vitor" + " " + "Tomirotte") #com espaco
print("Nome completo (4a forma)" + "Vitor", "Tomirotte") #com espaco, mas com virgula
print("Nome completo (5a forma)", nome_completo_aspas) #com quebra de linha
print("Nome completo (6a forma)", nome_completo_quebra) #com quebra de linha
print("Nome completo (7a forma): %s" % nome_completo) #substituição de variável
print("Nome completo (8a forma): %s %s" % (nome, sobrenome)) #substituição de variável com dois valores
print("Nome completo (9a forma): {nome} {sobrenome}") #substituição de variável com dois valores usando format

