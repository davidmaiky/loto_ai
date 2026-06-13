"""
Exemplos de uso do sistema via código Python
"""
import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

from src import DataLoader, LotofacilAnalyzer, LotofacilGenerator
from utils import format_game_display, get_statistics_summary


def exemplo_basico():
    """Exemplo básico de uso"""
    print("="*60)
    print("EXEMPLO 1: Uso Básico")
    print("="*60)
    
    # 1. Carregar dados
    loader = DataLoader()
    success, msg = loader.load_file('data/exemplo_resultados.csv')
    print(f"\n✅ {msg}")
    
    # 2. Criar analisador
    analyzer = LotofacilAnalyzer(loader)
    
    # 3. Criar gerador
    generator = LotofacilGenerator(analyzer)
    
    # 4. Gerar números aleatórios
    jogos = generator.generate_random(3)
    
    print("\n🎲 Jogos Gerados (Aleatório):")
    for i, jogo in enumerate(jogos, 1):
        print(f"  Jogo {i}: {format_game_display(jogo)}")


def exemplo_analise_detalhada():
    """Exemplo de análise estatística detalhada"""
    print("\n" + "="*60)
    print("EXEMPLO 2: Análise Estatística Detalhada")
    print("="*60)
    
    loader = DataLoader()
    loader.load_file('data/exemplo_resultados.csv')
    
    analyzer = LotofacilAnalyzer(loader)
    
    # Resumo
    summary = analyzer.get_summary_statistics()
    print(f"\n📊 Resumo:")
    print(f"  Total de sorteios: {summary['total_sorteios']}")
    print(f"  Número mais frequente: {summary['numero_mais_frequente']}")
    print(f"  Números quentes: {summary['numeros_quentes']}")
    
    # Frequência
    freq_df = analyzer.get_frequency_analysis()
    print(f"\n📈 Top 5 Mais Frequentes:")
    for i, row in freq_df.head(5).iterrows():
        print(f"  {int(row['numero']):02d} - {int(row['frequencia'])} vezes ({row['percentual']:.1f}%)")
    
    # Atraso
    delay_df = analyzer.get_delay_analysis()
    print(f"\n⏰ Top 5 Maior Atraso:")
    for i, row in delay_df.head(5).iterrows():
        print(f"  {int(row['numero']):02d} - {int(row['atraso_atual'])} concursos")


def exemplo_geracao_inteligente():
    """Exemplo de geração com diferentes estratégias"""
    print("\n" + "="*60)
    print("EXEMPLO 3: Geração com Estratégias")
    print("="*60)
    
    loader = DataLoader()
    loader.load_file('data/exemplo_resultados.csv')
    
    analyzer = LotofacilAnalyzer(loader)
    generator = LotofacilGenerator(analyzer)
    
    # Estratégia balanceada
    print("\n⚖️ Estratégia BALANCEADA:")
    jogos = generator.generate_smart(2, strategy='balanced')
    for i, jogo in enumerate(jogos, 1):
        print(f"  Jogo {i}: {format_game_display(jogo)}")
        stats = get_statistics_summary(jogo)
        print(f"           Par/Ímpar: {stats['pares']}/{stats['impares']}")
    
    # Focada em quentes
    print("\n🔥 Estratégia FOCADA EM QUENTES:")
    jogos = generator.generate_smart(2, strategy='hot')
    for i, jogo in enumerate(jogos, 1):
        print(f"  Jogo {i}: {format_game_display(jogo)}")
    
    # Por colunas
    print("\n📐 Estratégia POR COLUNAS (3-3-3-3-3):")
    jogos = generator.generate_by_columns(2, [3, 3, 3, 3, 3])
    for i, jogo in enumerate(jogos, 1):
        print(f"  Jogo {i}: {format_game_display(jogo)}")


def exemplo_com_ia():
    """Exemplo de geração com IA"""
    print("\n" + "="*60)
    print("EXEMPLO 4: Geração com Inteligência Artificial")
    print("="*60)
    
    # Verificar APIs disponíveis
    apis = []
    if os.getenv('OPENAI_API_KEY') and os.getenv('OPENAI_API_KEY') != 'sua_chave_openai_aqui':
        apis.append('openai')
    if os.getenv('GEMINI_API_KEY') and os.getenv('GEMINI_API_KEY') != 'sua_chave_gemini_aqui':
        apis.append('gemini')
    if os.getenv('GROQ_API_KEY') and os.getenv('GROQ_API_KEY') != 'sua_chave_groq_aqui':
        apis.append('groq')
    
    if not apis:
        print("\n⚠️ Nenhuma API configurada!")
        print("Configure pelo menos uma API no arquivo .env para testar este exemplo.")
        return
    
    print(f"\n✅ APIs configuradas: {', '.join(apis)}")
    
    loader = DataLoader()
    loader.load_file('data/exemplo_resultados.csv')
    
    analyzer = LotofacilAnalyzer(loader)
    generator = LotofacilGenerator(analyzer)
    
    # Testar cada API disponível
    for api in apis:
        print(f"\n🤖 Gerando com {api.upper()}...")
        try:
            jogos = generator.generate_with_ai(api, num_games=2)
            for i, jogo in enumerate(jogos, 1):
                print(f"  Jogo {i}: {format_game_display(jogo)}")
                stats = get_statistics_summary(jogo)
                print(f"           Par/Ímpar: {stats['pares']}/{stats['impares']}, Soma: {stats['soma_total']}")
        except Exception as e:
            print(f"  ❌ Erro: {e}")


def exemplo_comparacao():
    """Exemplo de comparação de jogos"""
    print("\n" + "="*60)
    print("EXEMPLO 5: Comparação de Estratégias")
    print("="*60)
    
    loader = DataLoader()
    loader.load_file('data/exemplo_resultados.csv')
    
    analyzer = LotofacilAnalyzer(loader)
    generator = LotofacilGenerator(analyzer)
    
    print("\nGerando 1 jogo com cada método...\n")
    
    metodos = {
        'Aleatório': generator.generate_random(1)[0],
        'Ponderado': generator.generate_weighted(1)[0],
        'Balanceado': generator.generate_smart(1, 'balanced')[0],
        'Focado Quentes': generator.generate_smart(1, 'hot')[0],
        'Por Colunas': generator.generate_by_columns(1, [3, 3, 3, 3, 3])[0]
    }
    
    for nome, jogo in metodos.items():
        stats = get_statistics_summary(jogo)
        print(f"📊 {nome}:")
        print(f"   Números: {format_game_display(jogo)}")
        print(f"   Par/Ímpar: {stats['pares']}/{stats['impares']}")
        print(f"   Soma: {stats['soma_total']} | Média: {stats['media']:.1f}")
        print(f"   Distribuição: {stats['distribuicao_colunas']}")
        print()


def exemplo_exportacao():
    """Exemplo de exportação de resultados"""
    print("\n" + "="*60)
    print("EXEMPLO 6: Exportação de Resultados")
    print("="*60)
    
    import pandas as pd
    from datetime import datetime
    
    loader = DataLoader()
    loader.load_file('data/exemplo_resultados.csv')
    
    analyzer = LotofacilAnalyzer(loader)
    generator = LotofacilGenerator(analyzer)
    
    # Gerar vários jogos
    jogos = generator.generate_smart(5, strategy='balanced')
    
    # Criar DataFrame
    df = pd.DataFrame(jogos)
    df.columns = [f'num{i+1}' for i in range(15)]
    df.insert(0, 'jogo', range(1, len(df) + 1))
    
    # Adicionar estatísticas
    df['pares'] = df.iloc[:, 1:].apply(lambda row: sum(1 for n in row if n % 2 == 0), axis=1)
    df['impares'] = 15 - df['pares']
    df['soma'] = df.iloc[:, 1:16].sum(axis=1)
    
    # Salvar
    filename = f'jogos_gerados_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
    df.to_csv(filename, index=False)
    
    print(f"\n✅ {len(jogos)} jogos salvos em: {filename}")
    print(f"\n📄 Preview:")
    print(df.to_string(index=False))


if __name__ == "__main__":
    print("\n" + "="*60)
    print("EXEMPLOS DE USO - LOTOFÁCIL AI")
    print("="*60)
    
    # Executar todos os exemplos
    exemplo_basico()
    exemplo_analise_detalhada()
    exemplo_geracao_inteligente()
    exemplo_com_ia()
    exemplo_comparacao()
    exemplo_exportacao()
    
    print("\n" + "="*60)
    print("✅ TODOS OS EXEMPLOS EXECUTADOS!")
    print("="*60)
    print("\n💡 Dica: Explore cada função individualmente para entender melhor!")
    print()
