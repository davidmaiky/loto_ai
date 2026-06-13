"""
Visualização das diferenças entre jogos similares
"""

games = [
    [1, 2, 5, 6, 9, 11, 12, 13, 14, 16, 20, 22, 23, 24, 25],
    [1, 3, 4, 5, 6, 8, 10, 11, 12, 13, 14, 17, 18, 20, 21],
    [1, 2, 5, 6, 8, 10, 11, 12, 14, 16, 17, 19, 21, 22, 25],
    [2, 3, 4, 6, 8, 11, 12, 13, 14, 15, 16, 17, 19, 22, 23],
    [2, 3, 9, 12, 14, 15, 16, 17, 18, 19, 20, 21, 23, 24, 25],
    [1, 2, 3, 4, 6, 11, 12, 14, 15, 16, 19, 20, 23, 24, 25],
    [1, 2, 3, 4, 5, 6, 7, 12, 14, 15, 16, 17, 19, 21, 23],
    [1, 2, 3, 4, 6, 9, 10, 13, 16, 17, 18, 19, 21, 24, 25],
    [2, 4, 6, 7, 8, 10, 11, 12, 18, 19, 20, 21, 22, 23, 25],
    [1, 4, 5, 7, 8, 12, 13, 15, 16, 18, 19, 20, 21, 22, 25],
]

print("="*70)
print("👀 VISUALIZAÇÃO DAS DIFERENÇAS ENTRE JOGOS")
print("="*70)

# Encontrar os jogos mais similares
max_similarity = 0
most_similar_pair = (0, 0)

for i in range(len(games)):
    for j in range(i + 1, len(games)):
        common = len(set(games[i]) & set(games[j]))
        if common > max_similarity:
            max_similarity = common
            most_similar_pair = (i, j)

print(f"\n🔍 Jogos MAIS SIMILARES: Jogo {most_similar_pair[0]+1} e Jogo {most_similar_pair[1]+1}")
print(f"   Compartilham {max_similarity} números de 15 total\n")

i, j = most_similar_pair
game1 = set(games[i])
game2 = set(games[j])

print(f"Jogo {i+1}: {' '.join(f'{n:02d}' for n in games[i])}")
print(f"Jogo {j+1}: {' '.join(f'{n:02d}' for n in games[j])}")

print(f"\n✅ Números em COMUM ({len(game1 & game2)}):")
common = sorted(game1 & game2)
print(f"   {' '.join(f'{n:02d}' for n in common)}")

print(f"\n❌ Apenas no Jogo {i+1} ({len(game1 - game2)}):")
only1 = sorted(game1 - game2)
print(f"   {' '.join(f'{n:02d}' for n in only1)}")

print(f"\n❌ Apenas no Jogo {j+1} ({len(game2 - game1)}):")
only2 = sorted(game2 - game1)
print(f"   {' '.join(f'{n:02d}' for n in only2)}")

print("\n" + "="*70)
print("📊 RESUMO:")
print(f"   - Os jogos compartilham {max_similarity} números")
print(f"   - Mas têm {len(only1) + len(only2)} números DIFERENTES")
print(f"   - Portanto, SÃO JOGOS DISTINTOS ✓")
print("="*70)

# Mostrar todos os pares com alta similaridade
print("\n🔎 Todos os pares com 10+ números em comum:")
for i in range(len(games)):
    for j in range(i + 1, len(games)):
        common = len(set(games[i]) & set(games[j]))
        if common >= 10:
            different = 15 - common
            print(f"   Jogos {i+1} e {j+1}: {common} comuns, {different} diferentes")

print("\n" + "="*70)
