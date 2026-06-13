# 💰 Apostas com Múltiplos Números

## Descrição

O sistema Lotofácil AI agora suporta apostas com mais de 15 números, permitindo aumentar suas chances de acerto investindo mais em cada jogo.

## 📊 Tabela de Preços

| Números | Valor por Jogo | Combinações Possíveis |
|---------|---------------|----------------------|
| 15      | R$ 3,50       | 1                    |
| 16      | R$ 56,00      | 16                   |
| 17      | R$ 476,00     | 136                  |
| 18      | R$ 2.856,00   | 816                  |
| 19      | R$ 13.566,00  | 3.876                |
| 20      | R$ 54.264,00  | 15.504               |

## 🎯 Como Usar

### 1. Interface do Usuário

Na seção **"🎯 Geração de Números"**, você encontrará:

- **Quantidade de Números por Jogo**: Selecione entre 15 e 20 números
- **Valor por Jogo**: Mostra automaticamente o custo de cada jogo
- **Valor Total**: Calcula o investimento total baseado no número de jogos

### 2. Métodos de Geração Disponíveis

Todos os métodos de geração funcionam com qualquer quantidade de números:

#### 🤖 Inteligência Artificial
- Gera números usando IA (OpenAI, Gemini ou Groq)
- Para mais de 15 números, expande o jogo base com números ponderados

#### 🎲 Aleatório Puro
- Seleciona números completamente aleatórios
- Distribuição uniforme entre 1 e 25

#### 📊 Probabilidade Ponderada
- Usa análise estatística dos resultados anteriores
- Números mais frequentes têm maior chance de serem selecionados

#### 🧠 Estratégia Inteligente
- **Balanceada**: 45% quentes, 35% neutros, 20% frios
- **Quente**: 65% quentes, 25% neutros, 10% frios
- **Frio**: 15% quentes, 30% neutros, 55% frios
- **Mista**: Distribuição igual entre todas as categorias

#### 📐 Por Colunas
- Distribui números por faixas (1-5, 6-10, 11-15, 16-20, 21-25)
- A soma das colunas deve ser igual à quantidade de números selecionada
- Distribuição padrão automática baseada no total de números

### 3. Visualização de Resultados

Após gerar os números, o sistema mostra:

- ✅ Quantidade de jogos gerados
- 🔢 Números por jogo
- 💰 Investimento total
- 🎲 Cada jogo com seus números ordenados

### 4. Exportação

Os jogos podem ser exportados em formato CSV para facilitar a conferência e apostas online.

## 💡 Dicas de Uso

### Apostas de 16 Números (R$ 56,00)
- **Ideal para**: Apostadores que querem aumentar chances sem investir muito
- **Estratégia**: Use o método "Estratégia Inteligente - Balanceada"
- **Combinações**: Gera 16 apostas simples

### Apostas de 17 Números (R$ 476,00)
- **Ideal para**: Grupos de apostadores (bolões pequenos)
- **Estratégia**: Use "Inteligência Artificial" para melhor análise
- **Combinações**: Gera 136 apostas simples

### Apostas de 18+ Números (R$ 2.856,00+)
- **Ideal para**: Bolões maiores ou apostadores profissionais
- **Estratégia**: Combine diferentes métodos em múltiplos jogos
- **Atenção**: Investimento significativo - analise cuidadosamente

## 📈 Exemplo Prático

### Cenário: Bolão com 10 pessoas, orçamento de R$ 560,00

```
Configuração:
- Quantidade de Números: 16
- Quantidade de Jogos: 10
- Método: Estratégia Inteligente (Balanceada)

Resultado:
- Valor por Jogo: R$ 56,00
- Valor Total: R$ 560,00
- Valor por Pessoa: R$ 56,00
- Total de Combinações: 160 apostas simples
```

## ⚠️ Avisos Importantes

1. **Não há garantia de prêmios**: O sistema usa análise estatística e IA, mas loterias são jogos de azar
2. **Aposte com responsabilidade**: Estabeleça um orçamento e não ultrapasse
3. **Bolões**: Sempre formalize acordos em bolões com documentação apropriada
4. **Verificação**: Confira os números gerados antes de apostar

## 🔧 Funcionalidades Técnicas

### Métodos Adicionados

#### `generate_multiple_numbers()`
```python
games = generator.generate_multiple_numbers(
    num_numbers=17,      # 15 a 20
    num_games=5,         # quantidade de jogos
    method='smart',      # método de geração
    strategy='balanced'  # estratégia (se aplicável)
)
```

#### `calculate_bet_cost()`
```python
cost = generator.calculate_bet_cost(
    num_numbers=18,
    num_games=3
)
# Retorna: 8568.00 (R$ 2.856,00 × 3)
```

## 📝 Notas de Desenvolvimento

- Todos os métodos de geração foram adaptados para suportar 15-20 números
- A distribuição por colunas é ajustada automaticamente
- O sistema valida a soma das distribuições
- Cálculo de custo é feito automaticamente
- Interface responsiva mostra valores em tempo real

## 🚀 Futuras Melhorias

- [ ] Análise de retorno sobre investimento (ROI)
- [ ] Simulação de cenários com diferentes quantidades de números
- [ ] Histórico de jogos e resultados
- [ ] Comparação de custo-benefício entre diferentes estratégias
- [ ] Geração de bolões otimizados
