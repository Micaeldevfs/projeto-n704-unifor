# sistema_filmes.py

#      Equipe:
#      José Teófilo Silva Junior 2326318 
#      Gabriel de Paula Pinto Façanha 2326319
#      Micael Duarte de Oliveira Neves 2326153
#      José Airton Jorge Ferreira da Silva 2326337
#      José Wellington Paiva Lopes Junior 2315077
#      Andre Augusto Cesar Queiroz de Souza 2326177

# Lista de filmes: cada filme é um dicionário {titulo, genero, nota}
filmes = []

# RF01: cadastrar filme
def cadastrar_filme(titulo, genero, nota):
    filmes.append({"titulo": titulo, "genero": genero, "nota": nota})

# RF02: listar filmes (list comprehension)
def listar_filmes(lista_filmes):
    return [f"{f['titulo']} ({f['genero']}) - Nota: {f['nota']}" for f in lista_filmes]

# RF03: calcular média das notas (lambda)
calcular_media_notas = lambda lista_filmes: sum(f["nota"] for f in lista_filmes) / len(lista_filmes) if lista_filmes else 0

# RF04: recomendar por gênero (list comprehension)
def recomendar_por_genero(lista_filmes, genero):
    return [f for f in lista_filmes if f["genero"].lower() == genero.lower()]

# RF05: recomendar por nota mínima (list comprehension)
def recomendar_por_nota(lista_filmes, nota_minima):
    return [f for f in lista_filmes if f["nota"] >= nota_minima]

# RF06: função de alta ordem (aplica transformação nas notas)
def aplicar_funcao_notas(func, lista_filmes):
    for f in lista_filmes:
        f["nota"] = func(f["nota"])

# Closure: cria recomendador por palavra-chave no título
def gerar_recomendador_por_palavra(chave):
    def recomendador(lista_filmes):
        return [f for f in lista_filmes if chave.lower() in f["titulo"].lower()]
    return recomendador

# ----------------------------
# Exemplo de uso
if __name__ == "__main__":
    cadastrar_filme("Matrix", "Ação", 9.0)
    cadastrar_filme("O Senhor dos Anéis", "Fantasia", 10.0)
    cadastrar_filme("Interestelar", "Ficção", 9.5)
    cadastrar_filme("Frozen", "Animação", 7.0)
    cadastrar_filme("Toy Story", "Animação", 8.5)

    print("📽️ Lista de Filmes:")
    for f in listar_filmes(filmes):
        print(f)

    print("\n🎯 Recomendação por gênero 'Animação':")
    for f in listar_filmes(recomendar_por_genero(filmes, "Animação")):
        print(f)

    print("\n⭐ Recomendação por nota mínima 9.0:")
    for f in listar_filmes(recomendar_por_nota(filmes, 9.0)):
        print(f)

    print("\n📊 Média das notas dos filmes:", calcular_media_notas(filmes))

    print("\n🔧 Aplicando bônus de +0.5 nas notas (função de alta ordem):")
    aplicar_funcao_notas(lambda n: min(n + 0.5, 10), filmes)
    for f in listar_filmes(filmes):
        print(f)

    print("\n🔎 Recomendador por palavra-chave 'to':")
    recomendador_to = gerar_recomendador_por_palavra("to")
    for f in listar_filmes(recomendador_to(filmes)):
        print(f)
