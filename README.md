# 🎲 Lotofácil AI - Gerador Inteligente de Números

Sistema avançado de geração de números da Lotofácil utilizando Inteligência Artificial e análise de padrões matemáticos.

## 🌟 Funcionalidades

- ✅ Importação de resultados anteriores (XLSX, CSV, TXT)
- 🤖 Integração com 3 provedores de IA:
  - OpenAI (GPT-4)
  - Google Gemini
  - Groq (Llama)
- 📊 Análise estatística avançada:
  - Frequência de números
  - Padrões de sequências
  - Números quentes e frios
  - Análise de pares e trios frequentes
- 🎯 Geração inteligente de jogos
- � **NOVO!** Apostas com múltiplos números (15 a 20 números)
- 💵 **NOVO!** Cálculo automático do valor das apostas
- �📈 Visualizações gráficas interativas
- 💾 Exportação de resultados

## 💰 Apostas com Múltiplos Números

O sistema agora suporta apostas com mais de 15 números, permitindo aumentar suas chances de acerto:

| Números | Valor      | Combinações |
|---------|-----------|-------------|
| 15      | R$ 3,50    | 1           |
| 16      | R$ 56,00   | 16          |
| 17      | R$ 476,00  | 136         |
| 18      | R$ 2.856,00 | 816         |
| 19      | R$ 13.566,00 | 3.876       |
| 20      | R$ 54.264,00 | 15.504      |

📖 Veja [APOSTAS_MULTIPLAS.md](APOSTAS_MULTIPLAS.md) para mais detalhes e exemplos.

## 🚀 Como Usar

### 1. Instalação

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/loto_ai.git
cd loto_ai

# Crie um ambiente virtual
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Instale as dependências
pip install -r requirements.txt
```

### 2. Configuração

Copie o arquivo `.env.example` para `.env` e adicione suas chaves de API:

```bash
copy .env.example .env
```

Edite o arquivo `.env` com suas credenciais:

```
OPENAI_API_KEY=sk-...
GEMINI_API_KEY=...
GROQ_API_KEY=gsk_...
```

### 3. Executar o Sistema

```bash
streamlit run app.py
```

O sistema abrirá automaticamente no navegador em `http://localhost:8501`

## 📁 Estrutura do Projeto

```
loto_ai/
│
├── app.py                      # Interface principal Streamlit
├── requirements.txt            # Dependências
├── .env.example               # Exemplo de configuração
├── README.md                  # Documentação
│
├── data/                      # Dados de entrada
│   └── exemplo_resultados.csv # Arquivo de exemplo
│
├── src/                       # Código fonte
│   ├── __init__.py
│   ├── data_loader.py         # Importação de arquivos
│   ├── analyzer.py            # Análise estatística
│   ├── ai_providers.py        # Integrações com IAs
│   └── generator.py           # Gerador de números
│
└── utils/                     # Utilitários
    ├── __init__.py
    └── validators.py          # Validações
```

## 📊 Formato dos Dados

### CSV/TXT
```
concurso,data,num1,num2,num3,num4,num5,num6,num7,num8,num9,num10,num11,num12,num13,num14,num15
3000,01/01/2024,01,02,03,05,06,08,09,11,14,16,18,20,22,23,25
```

### XLSX
Mesma estrutura em formato Excel.

## 🤖 Como Funciona a IA

O sistema utiliza IA para:

1. **Análise de Padrões**: Identifica tendências nos resultados históricos
2. **Probabilidade Inteligente**: Calcula probabilidades baseadas em múltiplos fatores
3. **Geração Otimizada**: Cria combinações que equilibram padrões históricos e aleatoriedade
4. **Validação**: Garante que os números gerados seguem regras da Lotofácil

## 🎯 Regras da Lotofácil

- 15 números por jogo
- Números de 1 a 25
- Sem repetição de números

## ⚠️ Aviso Legal

Este sistema é para fins educacionais e de entretenimento. Não há garantia de ganhos em jogos de loteria. Jogue com responsabilidade.

## 📝 Licença

MIT License

## 🤝 Contribuições

Contribuições são bem-vindas! Abra uma issue ou pull request.

---

**Desenvolvido com ❤️ e IA**
