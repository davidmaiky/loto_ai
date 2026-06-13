"""
Interface Streamlit para o sistema Lotofácil AI
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dotenv import load_dotenv
import os
from datetime import datetime

from src.data_loader import DataLoader
from src.analyzer import LotofacilAnalyzer
from src.generator import LotofacilGenerator
from src.ai_providers import AIProviderFactory

# Carregar variáveis de ambiente
load_dotenv()

# Configuração da página
st.set_page_config(
    page_title="Lotofácil AI",
    page_icon="🎲",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS customizado
st.markdown("""
<style>
    .main-header {
        text-align: center;
        color: #1f77b4;
        padding: 20px;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        color: white;
    }
    .number-ball {
        display: inline-block;
        width: 40px;
        height: 40px;
        line-height: 40px;
        border-radius: 50%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        text-align: center;
        margin: 5px;
        font-weight: bold;
        font-size: 16px;
    }
    .stat-card {
        padding: 20px;
        border-radius: 10px;
        background: #f0f2f6;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Inicializar session state
if 'data_loader' not in st.session_state:
    st.session_state.data_loader = None
if 'analyzer' not in st.session_state:
    st.session_state.analyzer = None
if 'generator' not in st.session_state:
    st.session_state.generator = None
if 'generated_games' not in st.session_state:
    st.session_state.generated_games = []
if 'num_numbers' not in st.session_state:
    st.session_state.num_numbers = 15
if 'bet_cost' not in st.session_state:
    st.session_state.bet_cost = 0.0


def _calculate_combinations(n: int) -> str:
    """Calcula quantas combinações de 15 números são possíveis com n números"""
    from math import comb
    combinations = comb(n, 15)
    return f"{combinations:,}"


def display_header():
    """Exibe o cabeçalho da aplicação"""
    st.markdown("""
    <div class="main-header">
        <h1>🎲 Lotofácil AI</h1>
        <p>Sistema Inteligente de Geração de Números com IA</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")


def display_numbers(numbers: list, label: str = ""):
    """Exibe números como bolinhas"""
    if label:
        st.markdown(f"**{label}**")
    
    html = '<div style="text-align: center;">'
    for num in numbers:
        html += f'<div class="number-ball">{num:02d}</div>'
    html += '</div>'
    
    st.markdown(html, unsafe_allow_html=True)


def sidebar_config():
    """Barra lateral de configuração"""
    with st.sidebar:
        st.title("⚙️ Configurações")
        
        st.markdown("### 🔑 APIs de IA")
        
        # Verificar APIs configuradas
        available_providers = []
        
        openai_key = os.getenv('OPENAI_API_KEY', '')
        gemini_key = os.getenv('GEMINI_API_KEY', '')
        groq_key = os.getenv('GROQ_API_KEY', '')
        anthropic_key = os.getenv('ANTHROPIC_API_KEY', '')
        
        if openai_key and openai_key != 'sua_chave_openai_aqui':
            available_providers.append('OpenAI')
            st.success("✅ OpenAI configurada")
        else:
            st.warning("⚠️ OpenAI não configurada")
        
        if gemini_key and gemini_key != 'sua_chave_gemini_aqui':
            available_providers.append('Gemini')
            st.success("✅ Gemini configurada")
        else:
            st.warning("⚠️ Gemini não configurada")
        
        if groq_key and groq_key != 'sua_chave_groq_aqui':
            available_providers.append('Groq')
            st.success("✅ Groq configurada")
        else:
            st.warning("⚠️ Groq não configurada")
            
        if anthropic_key and anthropic_key != 'sua_chave_anthropic_aqui':
            available_providers.append('Anthropic')
            st.success("✅ Anthropic (Claude) configurada")
        else:
            st.warning("⚠️ Anthropic não configurada")
        
        if not available_providers:
            st.error("❌ Nenhuma API configurada! Configure pelo menos uma API no arquivo .env")
        
        st.markdown("---")
        
        st.markdown("### 📖 Sobre")
        st.info("""
        **Lotofácil AI** utiliza inteligência artificial e análise estatística para gerar números baseados em padrões históricos.
        
        **Funcionalidades:**
        - 📊 Análise estatística avançada
        - 🤖 Geração com IA
        - 📈 Visualizações gráficas
        - 💾 Exportação de resultados
        """)
        
        return available_providers


def data_import_section():
    """Seção de importação de dados"""
    st.header("📁 Importação de Dados")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        uploaded_file = st.file_uploader(
            "Carregar arquivo com resultados anteriores",
            type=['xlsx', 'csv', 'txt'],
            help="Formatos aceitos: XLSX, CSV ou TXT. Deve conter colunas com os 15 números de cada concurso."
        )
    
    with col2:
        st.info("""
        **Formato esperado:**
        - Colunas: concurso, data, num1...num15
        - Números de 1 a 25
        - 15 números por linha
        """)
    
    if uploaded_file is not None:
        try:
            # Salvar arquivo temporariamente
            temp_path = f"temp_{uploaded_file.name}"
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            # Carregar dados
            data_loader = DataLoader()
            success, message = data_loader.load_file(temp_path)
            
            # Remover arquivo temporário
            os.remove(temp_path)
            
            if success:
                st.success(message)
                
                # Armazenar no session state
                st.session_state.data_loader = data_loader
                st.session_state.analyzer = LotofacilAnalyzer(data_loader)
                st.session_state.generator = LotofacilGenerator(st.session_state.analyzer)
                
                # Mostrar estatísticas básicas
                stats = data_loader.get_stats()
                
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric("Total de Concursos", stats.get('total_concursos', 0))
                
                with col2:
                    st.metric("Primeiro Concurso", stats.get('primeiro_concurso', 'N/A'))
                
                with col3:
                    st.metric("Último Concurso", stats.get('ultimo_concurso', 'N/A'))
                
                with col4:
                    if stats.get('data_fim'):
                        st.metric("Última Data", stats['data_fim'].strftime('%d/%m/%Y') if hasattr(stats['data_fim'], 'strftime') else str(stats['data_fim']))
                
            else:
                st.error(f"❌ {message}")
                
        except Exception as e:
            st.error(f"❌ Erro ao processar arquivo: {str(e)}")


def analysis_section():
    """Seção de análise estatística"""
    if st.session_state.analyzer is None:
        st.warning("⚠️ Importe um arquivo de dados primeiro!")
        return
    
    st.header("📊 Análise Estatística")
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📈 Frequência", 
        "🔥 Quentes & Frios", 
        "⏰ Atraso", 
        "👥 Pares",
        "📐 Distribuições",
        "🧮 Avançado (Soma/Primos)"
    ])
    
    with tab1:
        st.subheader("Frequência dos Números")
        freq_df = st.session_state.analyzer.get_frequency_analysis()
        
        if not freq_df.empty:
            # Gráfico de barras
            fig = px.bar(
                freq_df,
                x='numero',
                y='frequencia',
                title='Frequência de Cada Número',
                labels={'numero': 'Número', 'frequencia': 'Frequência'},
                color='frequencia',
                color_continuous_scale='Viridis'
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Mapa de Calor do Volante
            st.markdown("### Mapa de Calor - Volante 5x5")
            
            # Criar matriz 5x5 para o mapa de calor
            heatmap_data = []
            heatmap_text = []
            
            # Obter dict de frequências
            freq_dict = dict(zip(freq_df['numero'], freq_df['frequencia']))
            
            for row in range(5):
                row_data = []
                row_text = []
                for col in range(5):
                    num = row * 5 + col + 1
                    freq = freq_dict.get(num, 0)
                    row_data.append(freq)
                    row_text.append(f"{num:02d}<br>({freq})")
                heatmap_data.append(row_data)
                heatmap_text.append(row_text)
                
            fig_heatmap = go.Figure(data=go.Heatmap(
                z=heatmap_data,
                text=heatmap_text,
                texttemplate="%{text}",
                colorscale="YlOrRd",
                hoverinfo="text",
                showscale=True
            ))
            
            fig_heatmap.update_layout(
                title="Temperatura dos Números no Volante",
                xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, autorange="reversed"),
                height=400,
                width=400,
                margin=dict(l=20, r=20, t=40, b=20)
            )
            
            st.plotly_chart(fig_heatmap, use_container_width=True)
            
            # Tabela
            st.dataframe(freq_df, use_container_width=True)
    
    with tab2:
        st.subheader("Números Quentes e Frios")
        hot_cold = st.session_state.analyzer.get_hot_cold_numbers(10, 10)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 🔥 Números Quentes (Mais Frequentes)")
            display_numbers(hot_cold['hot'][:10])
        
        with col2:
            st.markdown("### 🧊 Números Frios (Menos Frequentes)")
            display_numbers(hot_cold['cold'][:10])
    
    with tab3:
        st.subheader("Análise de Atraso")
        delay_df = st.session_state.analyzer.get_delay_analysis()
        
        if not delay_df.empty:
            # Gráfico
            fig = px.bar(
                delay_df.head(15),
                x='numero',
                y='atraso_atual',
                title='Top 15 Números com Maior Atraso Atual',
                labels={'numero': 'Número', 'atraso_atual': 'Atraso (concursos)'},
                color='atraso_atual',
                color_continuous_scale='Reds'
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Tabela
            st.dataframe(delay_df, use_container_width=True)
    
    with tab4:
        st.subheader("Pares Mais Frequentes")
        pairs_df = st.session_state.analyzer.get_pair_analysis(20)
        
        if not pairs_df.empty:
            # Gráfico
            fig = px.bar(
                pairs_df,
                x='par',
                y='frequencia',
                title='Top 20 Pares Mais Frequentes',
                labels={'par': 'Par de Números', 'frequencia': 'Frequência'},
                color='frequencia',
                color_continuous_scale='Blues'
            )
            fig.update_xaxes(tickangle=45)
            st.plotly_chart(fig, use_container_width=True)
            
            # Tabela
            st.dataframe(pairs_df, use_container_width=True)
    
    with tab5:
        st.subheader("Distribuições")
        
        # Par/Ímpar
        st.markdown("### Par vs Ímpar")
        odd_even_df = st.session_state.analyzer.get_odd_even_analysis()
        
        if not odd_even_df.empty:
            fig = px.bar(
                odd_even_df.head(10),
                x=[f"{int(row['pares'])}P-{int(row['impares'])}I" for _, row in odd_even_df.head(10).iterrows()],
                y='frequencia',
                title='Distribuição Par/Ímpar Mais Comum',
                labels={'x': 'Distribuição', 'y': 'Frequência'},
                color='frequencia',
                color_continuous_scale='Greens'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Por Colunas
        st.markdown("### Distribuição por Colunas (1-5, 6-10, 11-15, 16-20, 21-25)")
        col_df = st.session_state.analyzer.get_column_analysis()
        
        if not col_df.empty:
            st.dataframe(col_df, use_container_width=True)

    with tab6:
        st.subheader("Análise Avançada")
        
        # SOMA
        st.markdown("### ➕ Soma dos Números")
        try:
            sum_stats = st.session_state.analyzer.get_sum_analysis()
            if sum_stats:
                col1, col2, col3, col4, col5 = st.columns(5)
                col1.metric("Mínimo", sum_stats['min'])
                col2.metric("Máximo", sum_stats['max'])
                col3.metric("Média", f"{sum_stats['media']:.1f}")
                col4.metric("Mediana", f"{sum_stats['mediana']:.1f}")
                col5.metric("Desvio Padrão", f"{sum_stats['desvio_padrao']:.1f}")
        except Exception as e:
            st.error(f"Erro ao calcular soma: {e}")
            
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # PRIMOS
            st.markdown("### 🔢 Números Primos")
            try:
                primes_df = st.session_state.analyzer.get_primes_analysis()
                if not primes_df.empty:
                    fig = px.bar(
                        primes_df,
                        x='qtd_primos',
                        y='frequencia',
                        title='Quantidade de Primos por Jogo',
                        labels={'qtd_primos': 'Qtd Primos', 'frequencia': 'Frequência'},
                        color='frequencia',
                        color_continuous_scale='Magma'
                    )
                    st.plotly_chart(fig, use_container_width=True)
            except Exception as e:
                st.error(f"Erro ao analisar primos: {e}")
                
        with col2:
            # REPETIDOS
            st.markdown("### 🔁 Repetidos do Anterior")
            try:
                repeats_df = st.session_state.analyzer.get_repeating_numbers_analysis()
                if not repeats_df.empty:
                    fig = px.bar(
                        repeats_df,
                        x='qtd_repetidos',
                        y='frequencia',
                        title='Quantidade de Repetidos do Anterior',
                        labels={'qtd_repetidos': 'Qtd Repetidos', 'frequencia': 'Frequência'},
                        color='frequencia',
                        color_continuous_scale='Plasma'
                    )
                    st.plotly_chart(fig, use_container_width=True)
            except Exception as e:
                st.error(f"Erro ao analisar repetidos: {e}")


def generation_section():
    """Seção de geração de números"""
    if st.session_state.generator is None:
        st.warning("⚠️ Importe um arquivo de dados primeiro!")
        return
    
    st.header("🎯 Geração de Números")
    
    # Botão para limpar jogos anteriores
    if st.session_state.generated_games:
        col_clear1, col_clear2 = st.columns([1, 4])
        with col_clear1:
            if st.button("🗑️ Limpar Jogos", type="secondary"):
                st.session_state.generated_games = []
                st.rerun()
        with col_clear2:
            st.info(f"📋 {len(st.session_state.generated_games)} jogo(s) na memória")
    
    # Linha 1: Método e Quantidade de jogos
    col1, col2 = st.columns([2, 1])
    
    with col1:
        generation_method = st.selectbox(
            "Método de Geração",
            [
                "🤖 Inteligência Artificial",
                "🎲 Aleatório Puro",
                "🎯 Aleatório com Alta Diversidade",
                "📊 Probabilidade Ponderada",
                "🧠 Estratégia Inteligente",
                "📐 Por Colunas"
            ]
        )
    
    with col2:
        num_games = st.number_input("Quantidade de Jogos", min_value=1, max_value=10, value=1)
    
    # Linha 2: Quantidade de números e valor da aposta
    st.markdown("### 💰 Configuração da Aposta")
    
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        num_numbers = st.selectbox(
            "Quantidade de Números por Jogo",
            options=[15, 16, 17, 18, 19, 20],
            index=0,
            help="Selecione quantos números deseja marcar em cada jogo"
        )
    
    with col2:
        bet_price = st.session_state.generator.BET_PRICES[num_numbers]
        st.metric("Valor por Jogo", f"R$ {bet_price:,.2f}")
    
    with col3:
        total_cost = st.session_state.generator.calculate_bet_cost(num_numbers, num_games)
        st.metric("Valor Total", f"R$ {total_cost:,.2f}")
    
    # Tabela de preços
    with st.expander("📋 Ver Tabela de Preços"):
        price_data = []
        for nums, price in st.session_state.generator.BET_PRICES.items():
            price_data.append({
                "Números": nums,
                "Valor": f"R$ {price:,.2f}",
                "Combinações": _calculate_combinations(nums)
            })
        st.table(pd.DataFrame(price_data))
    
    # Botão de gerar
    st.markdown("<br>", unsafe_allow_html=True)
    generate_button = st.button("🚀 Gerar Números", type="primary", use_container_width=True)
    
    # Configurações específicas por método
    if "Alta Diversidade" in generation_method:
        st.markdown("### ⚙️ Configuração de Diversidade")
        min_different = st.slider(
            "Números mínimos diferentes entre jogos",
            min_value=3,
            max_value=8,
            value=5,
            help="Quanto maior, mais diferentes serão os jogos entre si. Valores altos podem limitar a quantidade de jogos possíveis."
        )
        st.info(f"💡 Com {min_different} números diferentes, os jogos terão no máximo {15-min_different} números em comum")
    
    elif "Inteligência Artificial" in generation_method:
        st.markdown("### Configuração da IA")
        
        col1, col2 = st.columns(2)
        
        with col1:
            ai_provider = st.selectbox(
                "Provedor de IA",
                ["openai", "gemini", "groq", "anthropic"],
                format_func=lambda x: {"openai": "OpenAI (GPT-4)", "gemini": "Google Gemini", "groq": "Groq (Llama)", "anthropic": "Anthropic (Claude)"}[x]
            )
            
            temperature = st.slider(
                "Criatividade (Temperatura)",
                min_value=0.0,
                max_value=1.5,
                value=0.8,
                step=0.1,
                help="Valores menores geram resultados mais focados em padrões matemáticos. Valores maiores aumentam a aleatoriedade e criatividade."
            )
        
        with col2:
            st.info(f"Usando API: **{ai_provider.upper()}**")
            st.caption(f"Temperatura atual: {temperature} - {'Conservadora' if temperature < 0.5 else 'Equilibrada' if temperature < 1.0 else 'Criativa'}")
    
    elif "Estratégia Inteligente" in generation_method:
        st.markdown("### Configuração da Estratégia")
        
        strategy = st.selectbox(
            "Tipo de Estratégia",
            ["balanced", "hot", "cold", "mixed"],
            format_func=lambda x: {
                "balanced": "⚖️ Balanceada (50% quentes, 30% neutros, 20% frios)",
                "hot": "🔥 Focada em Quentes (70% quentes)",
                "cold": "🧊 Focada em Frios (60% frios)",
                "mixed": "🔀 Mista (distribuição igual)"
            }[x]
        )
    
    elif "Por Colunas" in generation_method:
        st.markdown("### Distribuição por Colunas")
        st.info(f"📊 Total de números a distribuir: **{num_numbers}**")
        
        col1, col2, col3, col4, col5 = st.columns(5)
        
        # Distribuição padrão baseada no número de números
        default_per_col = num_numbers // 5
        remainder = num_numbers % 5
        
        with col1:
            c1 = st.number_input("1-5", min_value=0, max_value=5, value=min(default_per_col + (1 if remainder > 0 else 0), 5))
        with col2:
            c2 = st.number_input("6-10", min_value=0, max_value=5, value=min(default_per_col + (1 if remainder > 1 else 0), 5))
        with col3:
            c3 = st.number_input("11-15", min_value=0, max_value=5, value=min(default_per_col + (1 if remainder > 2 else 0), 5))
        with col4:
            c4 = st.number_input("16-20", min_value=0, max_value=5, value=min(default_per_col + (1 if remainder > 3 else 0), 5))
        with col5:
            c5 = st.number_input("21-25", min_value=0, max_value=5, value=min(default_per_col + (1 if remainder > 4 else 0), 5))
        
        distribution = [c1, c2, c3, c4, c5]
        
        if sum(distribution) != num_numbers:
            st.error(f"❌ A soma deve ser {num_numbers}! Atual: {sum(distribution)}")
    
    # FILTROS AVANÇADOS
    st.markdown("---")
    use_advanced_filters = st.checkbox("🔍 Ativar Filtros Avançados (Soma, Primos, Repetidos)", value=False, help="Filtra os jogos gerados para atender a critérios estatísticos, aumentando a assertividade.")
    
    filters = None
    if use_advanced_filters:
        with st.expander("Configurar Filtros", expanded=True):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("#### ➕ Soma")
                sum_range = st.slider("Intervalo de Soma", 120, 260, (180, 210), help="A soma dos 15 números geralmente fica entre 180 e 210.")
            
            with col2:
                st.markdown("#### 🔢 Primos")
                primes_range = st.slider("Qtd. de Primos", 1, 15, (4, 7), help="Geralmente saem entre 4 e 7 números primos.")
            
            with col3:
                st.markdown("#### 🔁 Repetidos")
                repeats_range = st.slider("Qtd. Repetidos (do anterior)", 5, 15, (8, 10), help="Geralmente repetem de 8 a 10 números do concurso anterior.")
            
            filters = {
                'sum_range': sum_range,
                'primes_range': primes_range,
                'repeats_range': repeats_range
            }
            
            st.caption("⚠️ Nota: O uso de filtros rigorosos pode aumentar o tempo de geração ou falhar se não houver combinações possíveis no número de tentativas.")
    
    # Gerar números
    if generate_button:
        with st.spinner("🔮 Gerando números..."):
            try:
                # Determinar método base
                if "Inteligência Artificial" in generation_method:
                    method = 'ai'
                    kwargs = {
                        'provider_name': ai_provider,
                        'api_key': None,
                        'temperature': temperature
                    }
                elif "Aleatório" in generation_method:
                    method = 'random'
                    kwargs = {'filters': filters}
                elif "Probabilidade Ponderada" in generation_method:
                    method = 'weighted'
                    kwargs = {'filters': filters}
                elif "Estratégia Inteligente" in generation_method:
                    method = 'smart'
                    kwargs = {'strategy': strategy, 'filters': filters}
                elif "Por Colunas" in generation_method:
                    method = 'by_columns'
                    if sum(distribution) == num_numbers:
                        kwargs = {'distribution': distribution}
                        if filters:
                             st.warning("⚠️ Filtros avançados não são aplicados no método 'Por Colunas'.")
                    else:
                        st.error(f"❌ A soma da distribuição deve ser {num_numbers}! Atual: {sum(distribution)}")
                        return
                else:
                    method = 'random'
                    kwargs = {'filters': filters}
                
                # Gerar jogos com a quantidade de números especificada
                if num_numbers == 15:
                    # Usar métodos originais para 15 números
                    if "Inteligência Artificial" in generation_method:
                        games = st.session_state.generator.generate_with_ai(ai_provider, num_games, temperature=temperature)
                    elif "Alta Diversidade" in generation_method:
                        games = st.session_state.generator.generate_diverse(num_games, min_different)
                        if filters: st.warning("⚠️ Filtros avançados não aplicados em 'Alta Diversidade'.")
                    elif "Aleatório Puro" in generation_method:
                        games = st.session_state.generator.generate_random(num_games, filters=filters)
                    elif "Probabilidade Ponderada" in generation_method:
                        games = st.session_state.generator.generate_weighted(num_games, filters=filters)
                    elif "Estratégia Inteligente" in generation_method:
                        games = st.session_state.generator.generate_smart(num_games, strategy, filters=filters)
                    elif "Por Colunas" in generation_method:
                        games = st.session_state.generator.generate_by_columns(num_games, distribution)
                    else:
                        games = st.session_state.generator.generate_random(num_games, filters=filters)
                else:
                    # Usar novo método para mais de 15 números
                    games = st.session_state.generator.generate_multiple_numbers(
                        num_numbers=num_numbers,
                        num_games=num_games,
                        method=method,
                        **kwargs
                    )
                
                # Verificar duplicatas antes de salvar (segurança extra)
                unique_games = []
                games_set = set()
                for game in games:
                    game_tuple = tuple(sorted(game))
                    if game_tuple not in games_set:
                        unique_games.append(game)
                        games_set.add(game_tuple)
                
                # Avisar se houve duplicatas (não deveria acontecer)
                if len(unique_games) < len(games):
                    st.warning(f"⚠️ Foram removidas {len(games) - len(unique_games)} duplicata(s). Gerando jogos adicionais...")
                    # Gerar jogos adicionais para completar
                    additional_needed = len(games) - len(unique_games)
                    if num_numbers == 15:
                        if "Aleatório" in generation_method:
                            additional_games = st.session_state.generator.generate_random(additional_needed)
                        elif "Probabilidade Ponderada" in generation_method:
                            additional_games = st.session_state.generator.generate_weighted(additional_needed)
                        elif "Estratégia Inteligente" in generation_method:
                            additional_games = st.session_state.generator.generate_smart(additional_needed, strategy)
                        else:
                            additional_games = st.session_state.generator.generate_random(additional_needed)
                    else:
                        additional_games = st.session_state.generator.generate_multiple_numbers(
                            num_numbers=num_numbers,
                            num_games=additional_needed,
                            method=method,
                            **kwargs
                        )
                    
                    # Adicionar apenas jogos únicos
                    for game in additional_games:
                        game_tuple = tuple(sorted(game))
                        if game_tuple not in games_set and len(unique_games) < num_games:
                            unique_games.append(game)
                            games_set.add(game_tuple)
                
                st.session_state.generated_games = unique_games
                st.session_state.num_numbers = num_numbers
                st.session_state.bet_cost = total_cost
                
                st.success(f"✅ {len(unique_games)} jogo(s) único(s) gerado(s) com sucesso!")
                st.info(f"💰 Custo total: R$ {total_cost:,.2f}")
                
            except Exception as e:
                st.error(f"❌ Erro ao gerar números: {str(e)}")
                import traceback
                st.error(traceback.format_exc())
    
    # Exibir jogos gerados
    if st.session_state.generated_games:
        st.markdown("---")
        st.markdown("## 🎲 Jogos Gerados")
        
        # Verificação final de duplicatas (segurança)
        all_games_unique = len(st.session_state.generated_games) == len(set(tuple(g) for g in st.session_state.generated_games))
        
        if not all_games_unique:
            st.error("⚠️ AVISO: Foram detectados jogos duplicados! Clique em 'Gerar Números' novamente.")
        
        # Mostrar informações do custo
        if 'bet_cost' in st.session_state and 'num_numbers' in st.session_state:
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Jogos Gerados", len(st.session_state.generated_games))
            with col2:
                st.metric("Números por Jogo", st.session_state.num_numbers)
            with col3:
                st.metric("💰 Investimento Total", f"R$ {st.session_state.bet_cost:,.2f}")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        for idx, game in enumerate(st.session_state.generated_games, 1):
            with st.container():
                display_numbers(game, f"Jogo {idx} ({len(game)} números)")
                st.markdown("<br>", unsafe_allow_html=True)
        
        # Botão de exportação
        col1, col2, col3 = st.columns([1, 1, 2])
        
        with col1:
            # Exportar como CSV
            df_export = pd.DataFrame(st.session_state.generated_games)
            max_nums = max(len(game) for game in st.session_state.generated_games)
            df_export.columns = [f'num{i+1}' for i in range(max_nums)]
            df_export.insert(0, 'jogo', range(1, len(df_export) + 1))
            
            csv = df_export.to_csv(index=False)
            st.download_button(
                label="📥 Baixar CSV",
                data=csv,
                file_name=f"lotofacil_ai_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
        
        with col2:
            # Copiar para área de transferência
            text_games = "\n".join([" - ".join([f"{n:02d}" for n in game]) for game in st.session_state.generated_games])
            st.code(text_games, language=None)


def main():
    """Função principal"""
    display_header()
    
    available_providers = sidebar_config()
    
    # Seções principais
    data_import_section()
    
    if st.session_state.data_loader is not None:
        st.markdown("---")
        analysis_section()
        
        st.markdown("---")
        generation_section()
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 20px;">
        <p>🎲 <strong>Lotofácil AI</strong> - Sistema de Geração Inteligente de Números</p>
        <p style="font-size: 0.9em;">⚠️ Este sistema é para fins educacionais. Não há garantia de ganhos em loterias.</p>
        <p style="font-size: 0.8em;">Desenvolvido com ❤️ usando Streamlit, OpenAI, Gemini e Groq</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
