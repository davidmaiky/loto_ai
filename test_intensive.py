"""
Teste intensivo para tentar reproduzir o problema de duplicatas
"""
from src.data_loader import DataLoader
from src.analyzer import LotofacilAnalyzer
from src.generator import LotofacilGenerator


def test_intensive():
    """Teste intensivo gerando múltiplos lotes"""
    print("="*70)
    print("🔬 TESTE INTENSIVO DE DUPLICATAS")
    print("="*70)
    
    # Carregar dados
    loader = DataLoader()
    success, message = loader.load_file("data/exemplo_resultados.csv")
    
    if not success:
        print(f"❌ Erro: {message}")
        return False
    
    analyzer = LotofacilAnalyzer(loader)
    generator = LotofacilGenerator(analyzer)
    
    all_passed = True
    
    # Teste 1: Gerar 10 jogos, 10 vezes
    print("\n📊 Teste 1: Gerando 10 jogos, 10 vezes consecutivas")
    for batch in range(1, 11):
        games = generator.generate_random(10)
        unique = len(set(tuple(g) for g in games))
        
        if unique < len(games):
            print(f"   ❌ Lote {batch}: {len(games) - unique} duplicata(s) encontrada(s)!")
            all_passed = False
        else:
            print(f"   ✅ Lote {batch}: {len(games)} jogos únicos")
    
    # Teste 2: Tentar gerar 100 jogos de uma vez
    print("\n📊 Teste 2: Gerando 100 jogos de uma vez")
    try:
        games = generator.generate_random(100)
        unique = len(set(tuple(g) for g in games))
        
        if unique < len(games):
            print(f"   ❌ {len(games) - unique} duplicata(s) encontrada(s)!")
            # Mostrar algumas duplicatas
            seen = {}
            for i, game in enumerate(games, 1):
                g_tuple = tuple(game)
                if g_tuple in seen:
                    print(f"      Jogo {seen[g_tuple]} = Jogo {i}")
                    if all_passed:  # Mostrar apenas as primeiras
                        print(f"      Números: {game}")
                else:
                    seen[g_tuple] = i
            all_passed = False
        else:
            print(f"   ✅ {len(games)} jogos únicos gerados")
    except Exception as e:
        print(f"   ❌ Erro: {str(e)}")
        all_passed = False
    
    # Teste 3: Testar diferentes métodos
    print("\n📊 Teste 3: Testando todos os métodos com 20 jogos")
    methods = [
        ("Random", lambda: generator.generate_random(20)),
        ("Weighted", lambda: generator.generate_weighted(20)),
        ("Smart Balanced", lambda: generator.generate_smart(20, 'balanced')),
        ("By Columns", lambda: generator.generate_by_columns(20)),
    ]
    
    for method_name, method_func in methods:
        try:
            games = method_func()
            unique = len(set(tuple(g) for g in games))
            
            if unique < len(games):
                print(f"   ❌ {method_name}: {len(games) - unique} duplicata(s)!")
                all_passed = False
            else:
                print(f"   ✅ {method_name}: {len(games)} únicos")
        except Exception as e:
            print(f"   ❌ {method_name}: Erro - {str(e)}")
            all_passed = False
    
    # Teste 4: Geração com mais números
    print("\n📊 Teste 4: Jogos com 16-20 números")
    for num_nums in range(16, 21):
        try:
            games = generator.generate_multiple_numbers(num_nums, 15, 'random')
            unique = len(set(tuple(g) for g in games))
            
            if unique < len(games):
                print(f"   ❌ {num_nums} números: {len(games) - unique} duplicata(s)!")
                all_passed = False
            else:
                print(f"   ✅ {num_nums} números: {len(games)} únicos")
        except Exception as e:
            print(f"   ❌ {num_nums} números: Erro - {str(e)}")
            all_passed = False
    
    print("\n" + "="*70)
    if all_passed:
        print("✅ TODOS OS TESTES PASSARAM!")
        print("🎉 Nenhuma duplicata encontrada em nenhum teste!")
    else:
        print("❌ ALGUNS TESTES FALHARAM!")
        print("⚠️ Há problemas de duplicatas que precisam ser corrigidos!")
    print("="*70)
    
    return all_passed


if __name__ == "__main__":
    test_intensive()
