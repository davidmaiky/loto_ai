"""
Teste simulando comportamento do Streamlit - gerações sucessivas
"""
from src.data_loader import DataLoader
from src.analyzer import LotofacilAnalyzer
from src.generator import LotofacilGenerator


def test_streamlit_simulation():
    """Simula o que acontece quando o usuário clica no botão múltiplas vezes"""
    print("="*70)
    print("🎬 SIMULAÇÃO DE USO NO STREAMLIT")
    print("="*70)
    
    # Carregar dados (simula inicialização)
    loader = DataLoader()
    success, message = loader.load_file("data/exemplo_resultados.csv")
    
    if not success:
        print(f"❌ Erro: {message}")
        return False
    
    analyzer = LotofacilAnalyzer(loader)
    generator = LotofacilGenerator(analyzer)
    
    # Simular 5 cliques do usuário gerando 10 jogos cada
    print("\n🖱️ Simulando usuário clicando 5 vezes para gerar 10 jogos:")
    
    all_games_across_clicks = []
    
    for click in range(1, 6):
        print(f"\n   Click {click}: Gerando 10 jogos...")
        games = generator.generate_random(10)
        
        # Verificar duplicatas dentro deste lote
        unique_in_batch = len(set(tuple(g) for g in games))
        if unique_in_batch < len(games):
            print(f"      ❌ Duplicatas no lote: {len(games) - unique_in_batch}")
            return False
        else:
            print(f"      ✅ {len(games)} jogos únicos no lote")
        
        # Adicionar aos jogos totais (simula se o usuário não limpar)
        all_games_across_clicks.extend(games)
    
    # Verificar se há duplicatas entre os lotes
    print(f"\n🔍 Verificando duplicatas entre todos os {len(all_games_across_clicks)} jogos gerados:")
    unique_total = len(set(tuple(g) for g in all_games_across_clicks))
    
    if unique_total < len(all_games_across_clicks):
        duplicates = len(all_games_across_clicks) - unique_total
        print(f"   ⚠️ {duplicates} duplicata(s) entre diferentes cliques")
        print(f"   ℹ️ Isso é NORMAL - jogos aleatórios podem repetir entre diferentes gerações")
        print(f"   ℹ️ Solução: Limpar jogos antes de gerar novos")
    else:
        print(f"   ✅ Todos os {len(all_games_across_clicks)} jogos são únicos!")
    
    # Teste específico: Pedir 20 jogos únicos de uma vez
    print(f"\n🎯 Teste específico: Gerar 20 jogos únicos em uma chamada:")
    games_20 = generator.generate_random(20)
    unique_20 = len(set(tuple(g) for g in games_20))
    
    if unique_20 < len(games_20):
        print(f"   ❌ FALHOU: {len(games_20) - unique_20} duplicata(s) encontrada(s)!")
        
        # Mostrar as duplicatas
        seen = {}
        for i, game in enumerate(games_20, 1):
            g_tuple = tuple(game)
            if g_tuple in seen:
                print(f"\n   Jogo {seen[g_tuple]} é igual ao Jogo {i}:")
                print(f"   {game}")
            else:
                seen[g_tuple] = i
        return False
    else:
        print(f"   ✅ {len(games_20)} jogos únicos gerados")
    
    print("\n" + "="*70)
    print("✅ TESTE CONCLUÍDO!")
    print("📝 Conclusão:")
    print("   - Cada chamada gera jogos únicos ✓")
    print("   - Pode haver coincidências entre diferentes chamadas")
    print("   - Use o botão 'Limpar Jogos' antes de gerar novos")
    print("="*70)
    
    return True


if __name__ == "__main__":
    test_streamlit_simulation()
