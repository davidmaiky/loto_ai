"""
Teste para verificar que não há jogos duplicados
"""
from src.data_loader import DataLoader
from src.analyzer import LotofacilAnalyzer
from src.generator import LotofacilGenerator


def test_no_duplicates():
    """Testa se os métodos de geração não produzem jogos repetidos"""
    print("🧪 Testando geração de jogos sem duplicatas...")
    
    # Carregar dados de exemplo
    loader = DataLoader()
    success, message = loader.load_file("data/exemplo_resultados.csv")
    
    if not success:
        print(f"❌ Erro ao carregar dados: {message}")
        return False
    
    analyzer = LotofacilAnalyzer(loader)
    generator = LotofacilGenerator(analyzer)
    
    # Testar diferentes métodos e quantidades
    test_cases = [
        ("Random", lambda: generator.generate_random(20)),
        ("Weighted", lambda: generator.generate_weighted(20)),
        ("Smart Balanced", lambda: generator.generate_smart(20, 'balanced')),
        ("Smart Hot", lambda: generator.generate_smart(20, 'hot')),
        ("Smart Cold", lambda: generator.generate_smart(20, 'cold')),
        ("Smart Mixed", lambda: generator.generate_smart(20, 'mixed')),
        ("By Columns", lambda: generator.generate_by_columns(20, [3, 3, 3, 3, 3])),
        ("Multiple 16 nums", lambda: generator.generate_multiple_numbers(16, 20, 'random')),
        ("Multiple 17 nums", lambda: generator.generate_multiple_numbers(17, 15, 'weighted')),
        ("Multiple 18 nums", lambda: generator.generate_multiple_numbers(18, 10, 'smart', strategy='balanced')),
    ]
    
    all_passed = True
    
    for test_name, generate_func in test_cases:
        try:
            print(f"\n📊 Testando: {test_name}")
            games = generate_func()
            
            # Verificar duplicatas
            games_set = set()
            duplicates = []
            
            for i, game in enumerate(games):
                game_tuple = tuple(game)
                if game_tuple in games_set:
                    duplicates.append((i+1, game))
                else:
                    games_set.add(game_tuple)
            
            if duplicates:
                print(f"   ❌ FALHOU - {len(duplicates)} jogo(s) duplicado(s) encontrado(s):")
                for idx, game in duplicates:
                    print(f"      Jogo {idx}: {game}")
                all_passed = False
            else:
                print(f"   ✅ PASSOU - {len(games)} jogos únicos gerados")
                
        except Exception as e:
            print(f"   ❌ ERRO - {str(e)}")
            all_passed = False
    
    print("\n" + "="*70)
    if all_passed:
        print("✅ TODOS OS TESTES PASSARAM!")
        print("🎉 Nenhum jogo duplicado foi encontrado!")
    else:
        print("❌ ALGUNS TESTES FALHARAM!")
        print("⚠️ Corrija os problemas acima.")
    print("="*70)
    
    return all_passed


def test_large_batch():
    """Testa geração de lote grande de jogos"""
    print("\n\n🧪 Testando geração de lote grande (50 jogos)...")
    
    loader = DataLoader()
    success, message = loader.load_file("data/exemplo_resultados.csv")
    
    if not success:
        print(f"❌ Erro ao carregar dados: {message}")
        return False
    
    analyzer = LotofacilAnalyzer(loader)
    generator = LotofacilGenerator(analyzer)
    
    try:
        games = generator.generate_random(50)
        games_set = set(tuple(game) for game in games)
        
        if len(games_set) == len(games):
            print(f"✅ PASSOU - 50 jogos únicos gerados com sucesso!")
            return True
        else:
            duplicates = len(games) - len(games_set)
            print(f"❌ FALHOU - {duplicates} jogos duplicados encontrados!")
            return False
            
    except Exception as e:
        print(f"❌ ERRO - {str(e)}")
        return False


def main():
    """Executa todos os testes"""
    print("="*70)
    print("🔍 TESTE DE JOGOS DUPLICADOS - LOTOFÁCIL AI")
    print("="*70)
    
    test1 = test_no_duplicates()
    test2 = test_large_batch()
    
    print("\n" + "="*70)
    print("📊 RESULTADO FINAL:")
    if test1 and test2:
        print("   ✅ TODOS OS TESTES PASSARAM!")
        print("   🎯 Sistema gerando jogos únicos corretamente!")
    else:
        print("   ❌ ALGUNS TESTES FALHARAM!")
        print("   ⚠️ Verifique os erros acima.")
    print("="*70)


if __name__ == "__main__":
    main()
