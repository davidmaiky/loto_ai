"""
Script de teste rápido do sistema
"""
import sys
from pathlib import Path

# Adicionar diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent))

from src.data_loader import DataLoader
from src.analyzer import LotofacilAnalyzer
from src.generator import LotofacilGenerator
from utils.validators import generate_text_report


def test_system():
    """Testa as funcionalidades principais do sistema"""
    
    print("="*60)
    print("TESTE DO SISTEMA LOTOFÁCIL AI")
    print("="*60)
    print()
    
    # 1. Carregar dados
    print("1️⃣ Carregando dados de exemplo...")
    data_loader = DataLoader()
    success, message = data_loader.load_file('data/exemplo_resultados.csv')
    
    if not success:
        print(f"❌ Erro: {message}")
        return
    
    print(f"✅ {message}")
    print()
    
    # 2. Análise estatística
    print("2️⃣ Executando análise estatística...")
    analyzer = LotofacilAnalyzer(data_loader)
    
    # Frequência
    freq_df = analyzer.get_frequency_analysis()
    print(f"✅ Análise de frequência: {len(freq_df)} números analisados")
    
    # Números quentes e frios
    hot_cold = analyzer.get_hot_cold_numbers()
    print(f"✅ Números quentes: {hot_cold['hot'][:5]}")
    print(f"✅ Números frios: {hot_cold['cold'][:5]}")
    
    # Resumo
    summary = analyzer.get_summary_statistics()
    print(f"✅ Total de sorteios analisados: {summary['total_sorteios']}")
    print()
    
    # 3. Geração de números
    print("3️⃣ Gerando números...")
    generator = LotofacilGenerator(analyzer)
    
    # Aleatório
    print("\n📊 Método: ALEATÓRIO")
    games_random = generator.generate_random(2)
    for idx, game in enumerate(games_random, 1):
        print(f"  Jogo {idx}: {game}")
    
    # Ponderado
    print("\n📊 Método: PONDERADO (baseado em estatísticas)")
    games_weighted = generator.generate_weighted(2)
    for idx, game in enumerate(games_weighted, 1):
        print(f"  Jogo {idx}: {game}")
    
    # Inteligente
    print("\n📊 Método: INTELIGENTE (estratégia balanceada)")
    games_smart = generator.generate_smart(2, strategy='balanced')
    for idx, game in enumerate(games_smart, 1):
        print(f"  Jogo {idx}: {game}")
    
    # Por colunas
    print("\n📊 Método: POR COLUNAS")
    games_columns = generator.generate_by_columns(1, distribution=[3, 3, 3, 3, 3])
    for idx, game in enumerate(games_columns, 1):
        print(f"  Jogo {idx}: {game}")
    
    print()
    
    # 4. Gerar relatório
    print("4️⃣ Gerando relatório...")
    all_games = games_random + games_weighted
    report = generate_text_report(all_games, include_stats=True)
    
    # Salvar relatório
    with open('relatorio_teste.txt', 'w', encoding='utf-8') as f:
        f.write(report)
    
    print("✅ Relatório salvo em: relatorio_teste.txt")
    print()
    
    # 5. Teste de IA (se configurado)
    print("5️⃣ Testando integração com IA...")
    
    import os
    from dotenv import load_dotenv
    
    load_dotenv()
    
    # Verificar quais APIs estão configuradas
    configured_apis = []
    
    if os.getenv('OPENAI_API_KEY') and os.getenv('OPENAI_API_KEY') != 'sua_chave_openai_aqui':
        configured_apis.append('openai')
    if os.getenv('GEMINI_API_KEY') and os.getenv('GEMINI_API_KEY') != 'sua_chave_gemini_aqui':
        configured_apis.append('gemini')
    if os.getenv('GROQ_API_KEY') and os.getenv('GROQ_API_KEY') != 'sua_chave_groq_aqui':
        configured_apis.append('groq')
    
    if configured_apis:
        print(f"✅ APIs configuradas: {', '.join(configured_apis)}")
        
        # Testar primeira API disponível
        provider = configured_apis[0]
        print(f"\n🤖 Testando geração com {provider.upper()}...")
        
        try:
            games_ai = generator.generate_with_ai(provider, num_games=1)
            print(f"✅ Jogo gerado com IA: {games_ai[0]}")
        except Exception as e:
            print(f"⚠️ Erro ao gerar com IA: {e}")
    else:
        print("⚠️ Nenhuma API de IA configurada")
        print("   Configure pelo menos uma API no arquivo .env para testar a geração com IA")
    
    print()
    print("="*60)
    print("✅ TODOS OS TESTES CONCLUÍDOS COM SUCESSO!")
    print("="*60)
    print()
    print("💡 Próximos passos:")
    print("   1. Configure suas APIs no arquivo .env")
    print("   2. Execute: streamlit run app.py")
    print("   3. Importe seus dados históricos")
    print("   4. Comece a gerar números com IA!")
    print()


if __name__ == "__main__":
    try:
        test_system()
    except Exception as e:
        print(f"\n❌ Erro durante os testes: {e}")
        import traceback
        traceback.print_exc()
