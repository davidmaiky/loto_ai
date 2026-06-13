# 🎲 Lotofácil AI - Guia de Instalação

## 📋 Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)
- Conta em pelo menos uma das plataformas de IA:
  - [OpenAI](https://platform.openai.com/) (GPT-4)
  - [Google AI Studio](https://makersuite.google.com/) (Gemini)
  - [Groq](https://console.groq.com/) (Llama)

## 🚀 Instalação Passo a Passo

### 1. Clone ou baixe o projeto

```bash
git clone https://github.com/seu-usuario/loto_ai.git
cd loto_ai
```

### 2. Crie um ambiente virtual (recomendado)

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure as APIs

**Copie o arquivo de exemplo:**
```bash
copy .env.example .env
```

**Edite o arquivo `.env` com suas chaves:**

```env
# OpenAI (opcional)
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Google Gemini (opcional)
GEMINI_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

# Groq (opcional)
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

**Como obter as chaves:**

- **OpenAI:** https://platform.openai.com/api-keys
- **Gemini:** https://makersuite.google.com/app/apikey
- **Groq:** https://console.groq.com/keys

> ⚠️ **Importante:** Configure pelo menos uma API para usar a geração com IA!

### 5. Teste o sistema

```bash
python test_system.py
```

Se tudo estiver correto, você verá:
```
✅ TODOS OS TESTES CONCLUÍDOS COM SUCESSO!
```

### 6. Execute a aplicação

```bash
streamlit run app.py
```

A aplicação abrirá automaticamente no navegador em `http://localhost:8501`

## 📊 Preparar Dados Históricos

### Formato CSV

Crie um arquivo CSV com os resultados anteriores:

```csv
concurso,data,num1,num2,num3,num4,num5,num6,num7,num8,num9,num10,num11,num12,num13,num14,num15
3000,01/01/2024,01,02,03,05,06,08,09,11,14,16,18,20,22,23,25
3001,03/01/2024,02,03,04,05,07,09,10,12,14,15,18,20,22,24,25
```

### Formato XLSX

Use Excel ou LibreOffice com a mesma estrutura:
- Coluna A: concurso
- Coluna B: data
- Colunas C-Q: num1 até num15

### Formato TXT

Arquivo de texto com separadores:
```
concurso;data;num1;num2;num3;...
3000;01/01/2024;1;2;3;5;...
```

> 💡 **Dica:** Use o arquivo `data/exemplo_resultados.csv` como referência!

## 🔧 Solução de Problemas

### Erro: "No module named 'streamlit'"

```bash
pip install streamlit
```

### Erro: "OpenAI API key not configured"

Verifique se:
1. O arquivo `.env` existe
2. A chave está correta (sem espaços)
3. Não está usando o valor de exemplo

### Erro ao importar arquivo

Verifique se:
1. O arquivo tem 15 colunas de números
2. Os números estão entre 1 e 25
3. O formato está correto (CSV, XLSX ou TXT)

### A aplicação não abre no navegador

Tente acessar manualmente:
```
http://localhost:8501
```

Ou especifique uma porta diferente:
```bash
streamlit run app.py --server.port 8502
```

## 📱 Uso Básico

1. **Importe dados:** Clique em "Carregar arquivo" e selecione seu CSV/XLSX/TXT
2. **Analise:** Veja as estatísticas na aba "Análise Estatística"
3. **Gere números:** 
   - Escolha o método (IA, Aleatório, etc.)
   - Configure as opções
   - Clique em "Gerar Números"
4. **Exporte:** Baixe os resultados em CSV

## 🔐 Segurança das APIs

- ⚠️ **NUNCA** compartilhe suas chaves de API
- ⚠️ **NUNCA** faça commit do arquivo `.env` no Git
- ⚠️ Use variáveis de ambiente em produção
- ⚠️ Monitore o uso e custos das APIs

## 💰 Custos das APIs

- **OpenAI GPT-4:** ~$0.03 por 1000 tokens
- **Gemini:** Gratuito até certo limite
- **Groq:** Gratuito (por enquanto)

> 💡 Para evitar custos, use os métodos "Aleatório" ou "Probabilidade Ponderada"

## 📚 Recursos Adicionais

- [Documentação Streamlit](https://docs.streamlit.io/)
- [OpenAI API Docs](https://platform.openai.com/docs)
- [Gemini API Docs](https://ai.google.dev/docs)
- [Groq API Docs](https://console.groq.com/docs)

## 🤝 Suporte

Se encontrar problemas:
1. Verifique a seção "Solução de Problemas"
2. Execute `python test_system.py` para diagnosticar
3. Abra uma issue no GitHub

---

**Bom jogo e boa sorte! 🍀**
