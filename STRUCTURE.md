# 📁 Estrutura do Projeto - Lotofácil AI

```
loto_ai/
│
├── 📄 README.md                    # Documentação principal
├── 📄 INSTALL.md                   # Guia de instalação detalhado
├── 📄 QUICKSTART.md                # Início rápido
├── 📄 LICENSE                      # Licença MIT
├── 📄 requirements.txt             # Dependências Python
├── 📄 .env.example                 # Exemplo de configuração
├── 📄 .gitignore                   # Arquivos ignorados pelo Git
│
├── 🚀 app.py                       # Aplicação principal Streamlit
├── 🧪 test_system.py               # Script de testes
├── 📚 examples.py                  # Exemplos de uso via código
│
├── 📂 src/                         # Código fonte principal
│   ├── __init__.py
│   ├── data_loader.py              # Importação de dados (CSV/XLSX/TXT)
│   ├── analyzer.py                 # Análise estatística e padrões
│   ├── ai_providers.py             # Integração com APIs de IA
│   └── generator.py                # Geração de números
│
├── 📂 utils/                       # Utilitários
│   ├── __init__.py
│   └── validators.py               # Validações e formatações
│
└── 📂 data/                        # Dados
    └── exemplo_resultados.csv      # Arquivo de exemplo
```

## 📋 Descrição dos Módulos

### 🎯 Arquivos Principais

#### `app.py`
Interface web completa usando Streamlit com:
- Upload de arquivos (XLSX, CSV, TXT)
- Visualizações interativas
- Geração com múltiplos métodos
- Exportação de resultados

#### `test_system.py`
Script de teste que valida:
- Carregamento de dados
- Análises estatísticas
- Geração de números
- Integração com IAs

#### `examples.py`
Exemplos práticos de uso via Python:
- Uso básico do sistema
- Análise detalhada
- Diferentes estratégias
- Geração com IA
- Comparação de métodos
- Exportação de dados

### 📦 Módulo `src/`

#### `data_loader.py`
**Classe:** `DataLoader`

**Responsabilidades:**
- Carregar arquivos CSV, XLSX, TXT
- Validar estrutura dos dados
- Normalizar formatos
- Extrair informações dos sorteios

**Métodos principais:**
```python
load_file(file_path)              # Carrega arquivo
get_all_numbers()                 # Retorna todos os números
get_draws()                       # Lista de sorteios
get_stats()                       # Estatísticas básicas
```

#### `analyzer.py`
**Classe:** `LotofacilAnalyzer`

**Responsabilidades:**
- Análise de frequência dos números
- Identificação de números quentes/frios
- Análise de atrasos
- Padrões de pares
- Distribuições (par/ímpar, colunas)

**Métodos principais:**
```python
get_frequency_analysis()          # Frequência de cada número
get_hot_cold_numbers()            # Números quentes e frios
get_delay_analysis()              # Análise de atrasos
get_pair_analysis()               # Pares frequentes
get_odd_even_analysis()           # Distribuição par/ímpar
get_probability_weights()         # Pesos de probabilidade
```

#### `ai_providers.py`
**Classes:** `OpenAIProvider`, `GeminiProvider`, `GroqProvider`

**Responsabilidades:**
- Integração com APIs de IA
- Construção de prompts otimizados
- Parse de respostas
- Fallback em caso de erro

**Provedores disponíveis:**
- **OpenAI:** GPT-4 Turbo (pago, alta qualidade)
- **Gemini:** Google AI (gratuito com limites)
- **Groq:** Llama 3.1 70B (gratuito, rápido)

#### `generator.py`
**Classe:** `LotofacilGenerator`

**Responsabilidades:**
- Geração de números com IA
- Geração aleatória
- Geração ponderada por estatísticas
- Estratégias inteligentes
- Geração por colunas

**Métodos principais:**
```python
generate_with_ai(provider, num_games)     # Gera com IA
generate_random(num_games)                # Aleatório
generate_weighted(num_games)              # Ponderado
generate_smart(num_games, strategy)       # Inteligente
generate_by_columns(num_games, dist)      # Por colunas
```

**Estratégias disponíveis:**
- `balanced`: 50% quentes, 30% neutros, 20% frios
- `hot`: 70% quentes, 20% neutros, 10% frios
- `cold`: 10% quentes, 30% neutros, 60% frios
- `mixed`: Distribuição igual

### 🛠️ Módulo `utils/`

#### `validators.py`
**Funções utilitárias:**

```python
validate_numbers(numbers)              # Valida jogo (15 números, 1-25)
format_game_display(numbers)           # Formata para exibição
calculate_prize_simulation(game, drawn) # Simula acertos
get_statistics_summary(numbers)        # Estatísticas do jogo
compare_games(game1, game2)            # Compara dois jogos
generate_text_report(games)            # Gera relatório
```

### 📊 Módulo `data/`

#### `exemplo_resultados.csv`
Arquivo de exemplo com formato correto:
- 31 concursos de exemplo
- Formato: concurso, data, num1...num15
- Pode ser usado para testes

## 🔧 Fluxo de Dados

```
1. Upload de Arquivo (CSV/XLSX/TXT)
         ↓
2. DataLoader → Validação e Normalização
         ↓
3. LotofacilAnalyzer → Análise Estatística
         ↓
4. LotofacilGenerator → Geração de Números
         ↓
5. Exportação (CSV/Display)
```

## 🎨 Interface Streamlit

### Seções:

1. **Importação de Dados**
   - Upload de arquivos
   - Validação automática
   - Preview dos dados

2. **Análise Estatística**
   - Tab: Frequência (gráfico + tabela)
   - Tab: Quentes & Frios
   - Tab: Atraso
   - Tab: Pares frequentes
   - Tab: Distribuições

3. **Geração de Números**
   - Seleção de método
   - Configuração específica
   - Visualização dos jogos
   - Exportação CSV

4. **Configurações (Sidebar)**
   - Status das APIs
   - Informações do sistema

## 🔑 Variáveis de Ambiente

```env
OPENAI_API_KEY=sk-proj-...      # OpenAI (opcional)
GEMINI_API_KEY=AIzaSy...        # Gemini (opcional)
GROQ_API_KEY=gsk_...            # Groq (opcional)
DEFAULT_AI_PROVIDER=openai      # Provedor padrão
```

## 📈 Análises Disponíveis

### Estatísticas Básicas
- Total de concursos
- Intervalo de datas
- Números mais/menos frequentes

### Análises Avançadas
- Frequência absoluta e relativa
- Números quentes (top 10)
- Números frios (bottom 10)
- Atraso atual e médio
- Pares mais frequentes
- Sequências consecutivas
- Distribuição par/ímpar
- Distribuição por colunas (1-5, 6-10, etc.)

### Probabilidades
- Pesos calculados por:
  - Frequência histórica (60%)
  - Atraso atual (40%)

## 🎲 Métodos de Geração

1. **Inteligência Artificial**
   - Usa análise contextual
   - Balance automático
   - 3 provedores disponíveis

2. **Aleatório Puro**
   - Seleção completamente aleatória
   - Sem viés estatístico

3. **Probabilidade Ponderada**
   - Baseado em frequências
   - Considera atrasos
   - Pesos matemáticos

4. **Estratégia Inteligente**
   - 4 estratégias disponíveis
   - Ajuste de par/ímpar
   - Balance de distribuição

5. **Por Colunas**
   - Distribuição customizável
   - 5 faixas (1-5, 6-10, ...)
   - Controle preciso

## 🧪 Testes

Execute os testes:
```bash
python test_system.py
```

Saída esperada:
- ✅ Carregamento de dados
- ✅ Análise estatística
- ✅ Geração com múltiplos métodos
- ✅ Teste de IA (se configurado)

## 📚 Dependências Principais

- `streamlit`: Interface web
- `pandas`: Manipulação de dados
- `numpy`: Operações numéricas
- `plotly`: Visualizações interativas
- `openai`: API OpenAI
- `google-generativeai`: API Gemini
- `groq`: API Groq
- `openpyxl`: Leitura de Excel
- `python-dotenv`: Variáveis de ambiente

## 🚀 Comandos Úteis

```bash
# Instalar
pip install -r requirements.txt

# Testar
python test_system.py

# Executar exemplos
python examples.py

# Iniciar aplicação
streamlit run app.py

# Instalar dependência específica
pip install streamlit pandas numpy
```

## 📖 Documentação Adicional

- **README.md**: Visão geral e funcionalidades
- **INSTALL.md**: Instalação passo a passo
- **QUICKSTART.md**: Início rápido em 5 minutos
- **examples.py**: Código de exemplo comentado

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/nova-funcionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/nova-funcionalidade`)
5. Abra um Pull Request

## 📄 Licença

MIT License - Veja `LICENSE` para detalhes.

---

**Versão:** 1.0.0
**Última atualização:** Novembro 2024
