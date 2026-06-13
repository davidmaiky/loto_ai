"""
Teste rápido da correção de duplicatas
"""
from src.data_loader import DataLoader
from src.analyzer import LotofacilAnalyzer
from src.generator import LotofacilGenerator


def quick_test():
    print("="*70)
    print("🧪 TESTE RÁPIDO - Geração de 20 jogos")
    print("="*70)
    
    # Carregar dados
    loader = DataLoader()
    success, message = loader.load_file("data/exemplo_resultados.csv")
    
    if not success:
        print(f"❌ Erro: {message}")
        return
    
    print(f"✅ {message}")
    
    # Criar analyzer e generator
    analyzer = LotofacilAnalyzer(loader)
    generator = LotofacilGenerator(analyzer)
    
    # Testar geração aleatória de 20 jogos
    print("\n🎲 Gerando 20 jogos aleatórios...")
    games = generator.generate_random(20)
    
    # Verificar duplicatas
    unique_games = set(tuple(game) for game in games)
    
    print(f"\n📊 Resultados:")
    print(f"   - Jogos gerados: {len(games)}")
    print(f"   - Jogos únicos: {len(unique_games)}")
    print(f"   - Duplicatas: {len(games) - len(unique_games)}")
    
    if len(games) == len(unique_games):
        print("\n✅ SUCESSO! Todos os 20 jogos são únicos!")
    else:
        print("\n❌ ERRO! Existem jogos duplicados!")
    
    # Mostrar alguns jogos
    print("\n🎯 Primeiros 5 jogos gerados:")
    for i, game in enumerate(games[:5], 1):
        print(f"   Jogo {i}: {game}")
    
    print("\n" + "="*70)


if __name__ == "__main__":
    quick_test()
