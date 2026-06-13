"""
Verifica se os jogos fornecidos pelo usuário têm duplicatas
"""

# Jogos fornecidos pelo usuário
games_str = """
01 - 02 - 05 - 06 - 09 - 11 - 12 - 13 - 14 - 16 - 20 - 22 - 23 - 24 - 25
01 - 03 - 04 - 05 - 06 - 08 - 10 - 11 - 12 - 13 - 14 - 17 - 18 - 20 - 21
01 - 02 - 05 - 06 - 08 - 10 - 11 - 12 - 14 - 16 - 17 - 19 - 21 - 22 - 25
02 - 03 - 04 - 06 - 08 - 11 - 12 - 13 - 14 - 15 - 16 - 17 - 19 - 22 - 23
02 - 03 - 09 - 12 - 14 - 15 - 16 - 17 - 18 - 19 - 20 - 21 - 23 - 24 - 25
01 - 02 - 03 - 04 - 06 - 11 - 12 - 14 - 15 - 16 - 19 - 20 - 23 - 24 - 25
01 - 02 - 03 - 04 - 05 - 06 - 07 - 12 - 14 - 15 - 16 - 17 - 19 - 21 - 23
01 - 02 - 03 - 04 - 06 - 09 - 10 - 13 - 16 - 17 - 18 - 19 - 21 - 24 - 25
02 - 04 - 06 - 07 - 08 - 10 - 11 - 12 - 18 - 19 - 20 - 21 - 22 - 23 - 25
01 - 04 - 05 - 07 - 08 - 12 - 13 - 15 - 16 - 18 - 19 - 20 - 21 - 22 - 25
"""

# Parsear jogos
games = []
for line in games_str.strip().split('\n'):
    if line.strip():
        numbers = [int(n.strip()) for n in line.split('-')]
        games.append(sorted(numbers))

print("="*70)
print("🔍 VERIFICAÇÃO DE DUPLICATAS NOS JOGOS FORNECIDOS")
print("="*70)

# Mostrar todos os jogos
print("\n📋 Jogos fornecidos:")
for i, game in enumerate(games, 1):
    print(f"Jogo {i:2d}: {game}")

# Verificar duplicatas
print("\n🔎 Verificando duplicatas...")
games_set = set()
duplicates = []

for i, game in enumerate(games, 1):
    game_tuple = tuple(game)
    if game_tuple in games_set:
        # Encontrar o jogo original
        for j, prev_game in enumerate(games[:i-1], 1):
            if tuple(prev_game) == game_tuple:
                duplicates.append((j, i, game))
                break
    else:
        games_set.add(game_tuple)

if duplicates:
    print(f"\n❌ ENCONTRADAS {len(duplicates)} DUPLICATA(S):")
    for orig_idx, dup_idx, game in duplicates:
        print(f"\n   Jogo {orig_idx} = Jogo {dup_idx}")
        print(f"   Números: {game}")
else:
    print("\n✅ Nenhuma duplicata encontrada!")
    print(f"   Total: {len(games)} jogos únicos")

print("\n" + "="*70)
