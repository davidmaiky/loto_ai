# 🚀 Início Rápido - Lotofácil AI

## ⚡ Setup em 5 Minutos

### 1. Instalar dependências
```bash
pip install -r requirements.txt
```

### 2. Configurar API (escolha uma)

**Opção A - OpenAI (Recomendado para melhor qualidade):**
```bash
# Windows PowerShell
$env:OPENAI_API_KEY="sk-proj-sua-chave-aqui"

# Linux/Mac
export OPENAI_API_KEY="sk-proj-sua-chave-aqui"
```

**Opção B - Groq (Gratuito e rápido):**
```bash
# Windows PowerShell
$env:GROQ_API_KEY="gsk-sua-chave-aqui"

# Linux/Mac
export GROQ_API_KEY="gsk-sua-chave-aqui"
```

**Opção C - Gemini (Gratuito do Google):**
```bash
# Windows PowerShell
$env:GEMINI_API_KEY="sua-chave-aqui"

# Linux/Mac
export GEMINI_API_KEY="sua-chave-aqui"
```

### 3. Executar
```bash
streamlit run app.py
```

## 🎮 Teste Rápido (sem IA)

```bash
python test_system.py
```

## 📁 Seus Dados

Coloque seu arquivo CSV/XLSX na pasta `data/` com este formato:

```csv
concurso,data,num1,num2,num3,num4,num5,num6,num7,num8,num9,num10,num11,num12,num13,num14,num15
3000,01/01/2024,01,02,03,05,06,08,09,11,14,16,18,20,22,23,25
```

## 🔑 Obter Chaves de API

- **Groq (GRÁTIS):** [console.groq.com](https://console.groq.com/keys) ⭐ Recomendado para começar
- **OpenAI:** [platform.openai.com](https://platform.openai.com/api-keys) (pago, mais preciso)
- **Gemini:** [makersuite.google.com](https://makersuite.google.com/app/apikey) (grátis com limites)

## 💡 Dicas

1. **Sem API?** Use os métodos "Aleatório" ou "Probabilidade Ponderada" - não precisam de IA!
2. **Primeiro uso?** Teste com o arquivo de exemplo em `data/exemplo_resultados.csv`
3. **Erro?** Execute `python test_system.py` para diagnóstico

## 🎯 Fluxo Básico

1. Abra o navegador em `http://localhost:8501`
2. Faça upload do seu arquivo CSV/XLSX
3. Explore as análises na aba "Análise Estatística"
4. Gere números na aba "Geração de Números"
5. Baixe os resultados em CSV

## ⚠️ Problemas Comuns

**"No module named 'streamlit'"**
```bash
pip install streamlit
```

**"API key not configured"**
- Verifique se configurou a variável de ambiente OU
- Crie arquivo `.env` com a chave (copie `.env.example`)

**"Invalid file format"**
- Verifique se tem 15 colunas de números (1-25)
- Use o arquivo de exemplo como referência

## 📖 Documentação Completa

- `README.md` - Visão geral do projeto
- `INSTALL.md` - Guia detalhado de instalação

## 🎲 Pronto!

Agora é só gerar seus números e boa sorte! 🍀

---

**Lembre-se:** Este é um sistema educacional. Jogue com responsabilidade! ⚠️
