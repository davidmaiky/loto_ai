"""
Teste do novo método generate_diverse
"""
from src.data_loader import DataLoader
from src.analyzer import LotofacilAnalyzer
from src.generator import LotofacilGenerator


def test_diverse():
    print("="*70)
    print("🎯 TESTE DO MÉTODO generate_diverse")
    print("="*70)
    
    # Carregar dados
    loader = DataLoader()
    success, message = loader.load_file("data/exemplo_resultados.csv")
    
    if not success:
        print(f"❌ Erro: {message}")
        return
    
    analyzer = LotofacilAnalyzer(loader)
    generator = LotofacilGenerator(analyzer)
    
    # Teste com diferentes níveis de diversidade
    test_cases = [
        (10, 5, "Diversidade Baixa (máx 10 comuns)"),
        (10, 8, "Diversidade Média (máx 7 comuns)"),
        (10, 10, "Diversidade Alta (máx 5 comuns)"),
    ]
    
    for num_games, min_diff, description in test_cases:
        print(f"\n📊 {description}")
        print(f"   Gerando {num_games} jogos com mínimo {min_diff} números diferentes...")
        
        try:
            games = generator.generate_diverse(num_games, min_diff)
            
            # Verificar duplicatas
            unique = len(set(tuple(g) for g in games))
            if unique < len(games):
                print(f"   ❌ Duplicatas encontradas!")
                continue
            
            # Verificar diversidade
            max_common = 0
            min_common = 15
            total_common = 0
            comparisons = 0
            
            for i in range(len(games)):
                for j in range(i + 1, len(games)):
                    common = len(set(games[i]) & set(games[j]))
                    max_common = max(max_common, common)
                    min_common = min(min_common, common)
                    total_common += common
                    comparisons += 1
            
            avg_common = total_common / comparisons if comparisons > 0 else 0
            
            print(f"   ✅ {len(games)} jogos gerados com sucesso!")
            print(f"   📊 Estatísticas:")
            print(f"      - Números em comum (máximo): {max_common}")
            print(f"      - Números em comum (mínimo): {min_common}")
            print(f"      - Números em comum (média): {avg_common:.1f}")
            print(f"      - Números diferentes (mínimo): {15 - max_common}")
            
            if max_common <= (15 - min_diff):
                print(f"   ✅ Diversidade respeitada!")
            else:
                print(f"   ❌ Falha na diversidade!")
                
        except Exception as e:
            print(f"   ❌ Erro: {str(e)}")
    
    # Comparação: Aleatório vs Diverso
    print(f"\n\n🔬 COMPARAÇÃO: Aleatório vs Diverso")
    print(f"="*70)
    
    # Método aleatório
    print(f"\n🎲 Método Aleatório (10 jogos):")
    games_random = generator.generate_random(10)
    
    max_common_r = 0
    for i in range(len(games_random)):
        for j in range(i + 1, len(games_random)):
            common = len(set(games_random[i]) & set(games_random[j]))
            max_common_r = max(max_common_r, common)
    
    print(f"   - Máximo de números em comum: {max_common_r}")
    print(f"   - Mínimo de números diferentes: {15 - max_common_r}")
    
    # Método diverso
    print(f"\n🎯 Método Diverso (10 jogos, min_diff=8):")
    games_diverse = generator.generate_diverse(10, 8)
    
    max_common_d = 0
    for i in range(len(games_diverse)):
        for j in range(i + 1, len(games_diverse)):
            common = len(set(games_diverse[i]) & set(games_diverse[j]))
            max_common_d = max(max_common_d, common)
    
    print(f"   - Máximo de números em comum: {max_common_d}")
    print(f"   - Mínimo de números diferentes: {15 - max_common_d}")
    
    print(f"\n💡 CONCLUSÃO:")
    if max_common_d < max_common_r:
        print(f"   O método Diverso garante jogos mais diferentes!")
        print(f"   Redução: {max_common_r - max_common_d} números em comum a menos")
    else:
        print(f"   Ambos os métodos geraram jogos similares")
    
    print("\n" + "="*70)


if __name__ == "__main__":
    test_diverse()
