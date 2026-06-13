# 🚀 Guia Rápido - Apostas Múltiplas

## Como Usar a Nova Funcionalidade

### 1️⃣ Iniciar o Sistema

```bash
# Ativar ambiente virtual (se necessário)
.\loto\Scripts\activate

# Iniciar a aplicação
streamlit run app.py
```

### 2️⃣ Importar Dados

1. Clique em "Carregar arquivo com resultados anteriores"
2. Selecione seu arquivo CSV/XLSX com histórico da Lotofácil
3. Aguarde o carregamento dos dados

### 3️⃣ Configurar Aposta

Na seção **"🎯 Geração de Números"**:

1. **Método de Geração**: Escolha como gerar os números
   - 🤖 IA (requer API configurada)
   - 🎲 Aleatório
   - 📊 Probabilidade
   - 🧠 Estratégia Inteligente
   - 📐 Por Colunas

2. **Quantidade de Jogos**: Quantos jogos gerar (1-10)

3. **Quantidade de Números**: Selecione de 15 a 20 números
   - 15 números = R$ 3,50
   - 16 números = R$ 56,00
   - 17 números = R$ 476,00
   - 18 números = R$ 2.856,00
   - 19 números = R$ 13.566,00
   - 20 números = R$ 54.264,00

4. **Visualize o Custo**: O sistema mostra automaticamente:
   - Valor por jogo
   - Valor total

### 4️⃣ Gerar e Visualizar

1. Clique em **"🚀 Gerar Números"**
2. Veja seus jogos gerados com:
   - Números ordenados
   - Quantidade de números por jogo
   - Investimento total

### 5️⃣ Exportar

- **CSV**: Baixe para usar em sites de apostas online
- **Texto**: Copie diretamente da tela

## 💡 Exemplos Práticos

### Exemplo 1: Aposta Individual
```
Método: Estratégia Inteligente (Balanceada)
Jogos: 1
Números: 16
Custo: R$ 56,00
```

### Exemplo 2: Bolão com Amigos (5 pessoas)
```
Método: Inteligência Artificial
Jogos: 1
Números: 18
Custo Total: R$ 2.856,00
Por Pessoa: R$ 571,20
```

### Exemplo 3: Múltiplos Jogos
```
Método: Probabilidade Ponderada
Jogos: 5
Números: 15
Custo Total: R$ 17,50
```

## 📊 Ver Tabela Completa

Clique em **"📋 Ver Tabela de Preços"** para visualizar:
- Todos os valores (15-20 números)
- Quantidade de combinações
- Custo-benefício

## ⚠️ Dicas Importantes

✅ **Sempre revise** os números antes de apostar
✅ **Verifique o custo** total antes de confirmar
✅ **Use diferentes métodos** para comparar resultados
✅ **Para bolões**, formalize o acordo por escrito
✅ **Aposte com responsabilidade** - defina um orçamento

## 🆘 Solução de Problemas

### Problema: Erro ao gerar com IA
**Solução**: Verifique se a API está configurada no arquivo `.env`

### Problema: Soma incorreta na distribuição por colunas
**Solução**: Ajuste os valores para que a soma seja igual à quantidade de números selecionada

### Problema: Custo muito alto
**Solução**: Reduza a quantidade de números ou de jogos

## 📞 Mais Informações

- **Documentação Completa**: `APOSTAS_MULTIPLAS.md`
- **Changelog**: `CHANGELOG.md`
- **Testes**: Execute `python test_apostas_multiplas.py`

---

**Boa sorte! 🍀**
