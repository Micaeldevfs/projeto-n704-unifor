# testes.py
from sistema_filmes import cadastrar_filme, filmes, calcular_media_notas, recomendar_por_nota

# Resetando lista
filmes.clear()

# Teste cadastro
cadastrar_filme("Teste Filme", "Drama", 8.0)
assert len(filmes) == 1

# Teste média
cadastrar_filme("Outro Filme", "Ação", 6.0)
assert calcular_media_notas(filmes) == 7.0

# Teste recomendação por nota
result = recomendar_por_nota(filmes, 7.5)
assert any(f["titulo"] == "Teste Filme" for f in result)

print("✅ Todos os testes passaram!")
