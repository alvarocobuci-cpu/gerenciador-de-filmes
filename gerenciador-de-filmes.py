#1

entrada = input("Digite os títulos dos filmes separados por vírgula:")

#2

filmes = [filme.strip() for filme in entrada.split(",")]

#3

print("INFORMAÇÕES INICIAIS")
print(f"Quantidade de filmes cadastrados: {len(filmes)}")
print(f"Primeiro filme: {filmes[0]}")
print(f"Último filme: {filmes[-1]}")

#4

novo_final = input("Digite um filme para adicionar ao final da lista:")
filmes.append(novo_final.strip())

#5

novo_inicio = input("Digite um filme para adicionar no início da lista:")
filmes.insert(0, novo_inicio.strip())

#6

remover = input("Digite o nome de um filme para remover da lista:")
if remover.strip() in filmes:
    filmes.remove(remover.strip())
    print(f"O filme '{remover}' foi removido com sucesso!")
else:
    print(f"O filme '{remover}' não foi encontrado na lista.")

#7

print("LISTA EM ORDEM ALFABÉTICA")
filmes.sort()
print(filmes)

#8

print("LISTA EM ORDEM INVERSA")
filmes.reverse()
print(filmes)

#9

copia_filmes = filmes.copy()
filmes.clear()

#10

print("LISTAS FINAIS")
print(f"Lista original (agora vazia): {filmes}")
print(f"Cópia da lista original: {copia_filmes}")
