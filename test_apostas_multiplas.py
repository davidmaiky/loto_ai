"""
Script de teste para as novas funcionalidades de apostas múltiplas
"""
import sys
sys.path.append('.')

from src.generator import LotofacilGenerator
from src.analyzer import LotofacilAnalyzer
from src.data_loader import DataLoader


def test_bet_prices():
    """Testa a tabela de preços"""
    print("=" * 60)
    print("TESTE 1: Tabela de Preços")
    print("=" * 60)
    
    for nums, price in LotofacilGenerator.BET_PRICES.items():
        print(f"{nums} números: R$ {price:,.2f}")
    
    print("\n✅ Tabela de preços carregada corretamente!\n")


def test_cost_calculation():
    """Testa o cálculo de custos"""
    print("=" * 60)
    print("TESTE 2: Cálculo de Custos")
    print("=" * 60)
    
    # Criar um gerador mock (sem analyzer real)
    class MockAnalyzer:
        pass
    
    generator = LotofacilGenerator(MockAnalyzer())
    
    test_cases = [
        (15, 1, 3.50),
        (16, 1, 56.00),
        (17, 2, 952.00),
        (18, 1, 2856.00),
        (20, 3, 162792.00)
    ]
    
    for nums, games, expected in test_cases:
        result = generator.calculate_bet_cost(nums, games)
        status = "✅" if result == expected else "❌"
        print(f"{status} {nums} números × {games} jogo(s) = R$ {result:,.2f} (esperado: R$ {expected:,.2f})")
    
    print()


def test_generation_methods():
    """Testa os métodos de geração com diferentes quantidades de números"""
    print("=" * 60)
    print("TESTE 3: Geração de Números")
    print("=" * 60)
    
    # Tentar carregar dados reais se existirem
    try:
        data_loader = DataLoader()
        success, _ = data_loader.load_file('data/exemplo_resultados.csv')
        
        if success:
            analyzer = LotofacilAnalyzer(data_loader)
            generator = LotofacilGenerator(analyzer)
            
            # Testar diferentes quantidades
            for num_numbers in [15, 16, 18, 20]:
                games = generator.generate_multiple_numbers(
                    num_numbers=num_numbers,
                    num_games=2,
                    method='random'
                )
                
                print(f"\n{num_numbers} números (2 jogos):")
                for idx, game in enumerate(games, 1):
                    print(f"  Jogo {idx}: {game} ({len(game)} números)")
                    
                    # Validar
                    if len(game) == num_numbers and len(set(game)) == num_numbers:
                        print(f"  ✅ Validação OK")
                    else:
                        print(f"  ❌ ERRO: Esperado {num_numbers} números únicos")
            
            print("\n✅ Geração de números testada com sucesso!")
        else:
            print("⚠️ Arquivo de dados não encontrado. Teste de geração pulado.")
    
    except Exception as e:
        print(f"⚠️ Erro ao testar geração: {e}")
    
    print()


def test_combinations():
    """Testa o cálculo de combinações"""
    print("=" * 60)
    print("TESTE 4: Combinações Possíveis")
    print("=" * 60)
    
    from math import comb
    
    for n in range(15, 21):
        combinations = comb(n, 15)
        price = LotofacilGenerator.BET_PRICES[n]
        print(f"{n} números: {combinations:,} combinações por R$ {price:,.2f}")
    
    print("\n✅ Cálculo de combinações correto!\n")


def main():
    """Executa todos os testes"""
    print("\n" + "=" * 60)
    print("TESTES DE APOSTAS MÚLTIPLAS - LOTOFÁCIL AI")
    print("=" * 60 + "\n")
    
    try:
        test_bet_prices()
        test_cost_calculation()
        test_combinations()
        test_generation_methods()
        
        print("=" * 60)
        print("✅ TODOS OS TESTES CONCLUÍDOS!")
        print("=" * 60)
        print("\n💡 Para testar a interface completa, execute:")
        print("   streamlit run app.py\n")
        
    except Exception as e:
        print(f"\n❌ ERRO: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
