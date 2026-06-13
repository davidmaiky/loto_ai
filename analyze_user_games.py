"""
Verificação detalhada dos jogos enviados pelo usuário
"""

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
        games.append(numbers)

print("="*70)
print("🔍 ANÁLISE DETALHADA DOS JOGOS")
print("="*70)

# Mostrar todos os jogos formatados
print("\n📋 Jogos fornecidos:")
for i, game in enumerate(games, 1):
    print(f"Jogo {i:2d}: {' '.join(f'{n:02d}' for n in game)}")

# Comparar cada jogo com todos os outros
print("\n🔎 Comparação par a par:")
found_duplicates = False

for i in range(len(games)):
    for j in range(i + 1, len(games)):
        if games[i] == games[j]:
            print(f"   ❌ Jogo {i+1} = Jogo {j+1}")
            print(f"      {' '.join(f'{n:02d}' for n in games[i])}")
            found_duplicates = True

if not found_duplicates:
    print("   ✅ Nenhuma duplicata encontrada!")

# Verificar números diferentes entre jogos próximos
print("\n📊 Similaridade entre jogos consecutivos:")
for i in range(len(games) - 1):
    common = set(games[i]) & set(games[i+1])
    different = len(games[i]) - len(common)
    similarity = (len(common) / len(games[i])) * 100
    
    print(f"   Jogos {i+1} e {i+2}: {len(common)} números em comum ({similarity:.1f}% similar), {different} diferentes")

print("\n" + "="*70)
